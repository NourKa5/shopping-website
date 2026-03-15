from openai import OpenAI
from sqlalchemy.orm import Session
from app.models.item import Item
from app.config import OPENAI_API_KEY
from app.db.redis_client import redis_client

MAX_PROMPTS = 5
client = OpenAI(api_key=OPENAI_API_KEY)

def get_prompt_count(session_id: str) -> int:
    count = redis_client.get(f"chat_prompts:{session_id}")
    return int(count) if count else 0

def increment_prompt_count(session_id: str):
    key = f"chat_prompts:{session_id}"
    redis_client.incr(key)
    redis_client.expire(key, 3600)

def chat(message: str, session_id: str, db: Session):
    used = get_prompt_count(session_id)
    if used >= MAX_PROMPTS:
        return {"response": "You have reached the limit of 5 prompts per session.", "prompts_used": used, "prompts_remaining": 0}

    items = db.query(Item).all()
    product_list = "
".join([
        f"- {i.name} | Price: ${i.price} | Stock: {i.stock} | Category: {i.category} | Description: {i.description}"
        for i in items
    ])

    system_prompt = f"""You are a helpful shopping assistant for our online store.
You know all the products available in our store, including out-of-stock items.
Here is the current product catalog:

{product_list}

Help users with questions about these products. Be concise and helpful.
If a product is out of stock (stock = 0), mention that it is currently unavailable."""

    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": message}
            ],
            max_tokens=500
        )
        increment_prompt_count(session_id)
        used += 1
        return {
            "response": response.choices[0].message.content,
            "prompts_used": used,
            "prompts_remaining": max(0, MAX_PROMPTS - used)
        }
    except Exception as e:
        return {"response": f"Chat assistant is currently unavailable. Error: {str(e)}", "prompts_used": used, "prompts_remaining": MAX_PROMPTS - used}
