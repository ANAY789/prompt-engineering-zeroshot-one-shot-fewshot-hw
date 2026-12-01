from groq import generate_response
def run_activity():
    category = input("enter a category:").strip()
    item = input(f"enter a specific {category}:").strip()
    print("\n --- zero-shot ---")
    zero_prompt = f"is {item} a {category} answer yes or no"
    print(f"prompt:{zero_prompt}")
    print("response:",generate_response(zero_prompt,temperature=0.3,maxtokens=1024))
    print("\n --- one-shot ---")
    one_prompt = f"""determine if the item belongs to the category.
Example:
Category: fruit
Item: apple
Answer: Yes, apple is a fruit.

Now you try:
Category: {category}
Item: {item}
Answer:"""
    print("response:",generate_response(one_prompt,temperature=0.3,maxtokens=1024))
    print("\n --- few-shot ---")
    few_prompt = f"""determine if the item belongs to the category.
Example 1:
Category: fruit
Item: apple
Answer: Yes, apple is a fruit.

Example 2:
Category: fruit
Item: carrot
Answer: No, carrot is not a fruit. It's a vegetable.

Example 3:
Category: vehicle
Item: bicycle
Answer: Yes, bicycle is a vehicle.

Now you try:
Category: {category}
Item: {item}
Answer:"""
    print("response:",generate_response(few_prompt,temperature=0.3,maxtokens=1024))
    print("\n--- REFLECTION QUESTIONS ---")
    print("1. How did the responses differ between each approach?")
    print("2. Which approach gave the most helpful or creative response?")
    print("3. How did examples in few-shot prompts guide the output?")
    print("4. How could you apply these techniques to your own tasks?")
if __name__ == "__main__":
    run_activity()    