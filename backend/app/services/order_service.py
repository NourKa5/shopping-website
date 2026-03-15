from fastapi import HTTPException
from app.models.order import Order, OrderItem
from app.models.enums import OrderStatus
from app.repositories.order_repository import OrderRepository
from app.repositories.item_repository import ItemRepository

class OrderService:
    def __init__(self, order_repo: OrderRepository, item_repo: ItemRepository):
        self.order_repo = order_repo
        self.item_repo = item_repo

    def _recalc(self, order):
        order.total_price = sum(oi.price_at_purchase * oi.quantity for oi in order.order_items)

    def get_or_create_temp(self, user_id):
        order = self.order_repo.get_temp_order(user_id)
        if not order:
            order = Order(user_id=user_id, status=OrderStatus.TEMP, total_price=0.0)
            self.order_repo.create(order)
            order = self.order_repo.get_temp_order(user_id)
        return order

    def add_item(self, user_id, item_id, quantity):
        item = self.item_repo.get_by_id(item_id)
        if not item:
            raise HTTPException(status_code=404, detail="Item not found")
        if item.stock <= 0:
            raise HTTPException(status_code=400, detail=f"❌ {item.name} is out of stock")
        if quantity > item.stock:
            raise HTTPException(status_code=400, detail=f"❌ Only {item.stock} units of {item.name} available in stock")
        order = self.get_or_create_temp(user_id)
        existing = next((oi for oi in order.order_items if oi.item_id == item_id), None)
        if existing:
            new_qty = existing.quantity + quantity
            if new_qty > item.stock:
                raise HTTPException(status_code=400, detail=f"❌ Cannot add more than {item.stock} units")
            existing.quantity = new_qty
        else:
            oi = OrderItem(order_id=order.id, item_id=item_id, quantity=quantity, price_at_purchase=item.price)
            self.order_repo.add_order_item(oi)
            order.order_items.append(oi)
        self._recalc(order)
        self.order_repo.save(order)
        return {"message": f"✅ {item.name} added to order successfully!"}

    def remove_item(self, user_id, item_id):
        order = self.order_repo.get_temp_order(user_id)
        if not order:
            raise HTTPException(status_code=404, detail="No active order found")
        oi = next((x for x in order.order_items if x.item_id == item_id), None)
        if not oi:
            raise HTTPException(status_code=404, detail="Item not in order")
        self.order_repo.delete_order_item(oi)
        order.order_items = [x for x in order.order_items if x.item_id != item_id]
        if not order.order_items:
            self.order_repo.delete(order)
            return {"message": "Order deleted as it is now empty"}
        self._recalc(order)
        self.order_repo.save(order)
        return {"message": "Item removed from order"}

    def purchase(self, user_id, shipping_address):
        order = self.order_repo.get_temp_order(user_id)
        if not order:
            raise HTTPException(status_code=404, detail="No active order to purchase")
        if not order.order_items:
            raise HTTPException(status_code=400, detail="Order is empty")
        for oi in order.order_items:
            item = self.item_repo.get_by_id(oi.item_id)
            if not item or item.stock < oi.quantity:
                raise HTTPException(status_code=400, detail=f"❌ Insufficient stock for {item.name if item else oi.item_id}")
            self.item_repo.update_stock(item, item.stock - oi.quantity)
        order.status = OrderStatus.CLOSE
        order.shipping_address = shipping_address
        self._recalc(order)
        self.order_repo.save(order)
        return {"message": "🎉 Order purchased successfully!"}

    def get_orders(self, user_id):
        return self.order_repo.get_user_orders(user_id)

    def get_order(self, order_id, user_id):
        order = self.order_repo.get_by_id(order_id, user_id)
        if not order:
            raise HTTPException(status_code=404, detail="Order not found")
        return order

    def delete_temp(self, user_id):
        order = self.order_repo.get_temp_order(user_id)
        if not order:
            raise HTTPException(status_code=404, detail="No active order found")
        self.order_repo.delete(order)
        return {"message": "Order deleted successfully"}
