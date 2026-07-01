from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
import os 

load_dotenv()

llm = ChatGroq(
    model = "llama-3.1-8b-instant"

)

prompts = PromptTemplate(
    template = """You are a  classifier for an E-commerce chatbot.
    Possible  Questions are:
    1.greeting
    2.recommendation
    3.comparison
    4.price
    5.product_details
    6.tracking
    7.return_refund
    8.payment
    9.offers
    10.account
    11.support
    12.general
    13.shipping
    14.availability
    
    user Query : {text}
    
    Rules:
    Return ONLY one word.
- Do not return numbers.
- Do not return explanations.
- Do not return bullets.
- Example output:

tracking
price
offers
availability
    """,
    input_variables = ['text']
)


chain = prompts | llm

products = {
    "iphone 15": {
        "price": "₹74,999",
        "stock": "Available",
        "details": "Apple iPhone 15, 128GB, A16 Bionic Chip"
    },
    "samsung s24": {
        "price": "₹69,999",
        "stock": "Available",
        "details": "Samsung Galaxy S24, 256GB, Snapdragon"
    },
    "oneplus 12": {
        "price": "₹59,999",
        "stock": "Out of Stock",
        "details": "OnePlus 12, Snapdragon 8 Gen 3"
    }
}

orders = {
    "12345": "Out for Delivery",
    "54321": "Delivered",
    "99999": "Processing"
}

offers = [
    "10% Instant Discount on HDFC Cards",
    "No Cost EMI Available",
    "Free Shipping above ₹999"
]

last_product = None

responses = {
    "greeting": "Hello! Welcome to our store.",
    "recommendation": "Available Products:\n- iPhone 15\n- Samsung S24\n- OnePlus 12",
    "comparison": "Please tell me which products you want to compare.",
    "price": "Please provide the product name.",
    "product_details": "Please provide the product name.",
    "availability": "Please provide the product name.",
    "tracking": "Please enter your Order ID.",
    "shipping": "Delivery usually takes 3-7 business days.",
    "return_refund": "Products can be returned within 7 days.",
    "payment": "We support UPI, Cards, and Net Banking.",
    "offers": "Current offers are available on selected products.",
    "account": "Please visit Account Settings.",
    "support": "Please describe your issue.",
    "general": "Can you provide more details?"
}

while True :
    query = input("User:")
    if query.lower()=="exit":
        break
    
    
    response = chain.invoke({"text": query})
    intent = response.content.strip().lower()
    print("intent:",intent)
    
    product_name = None
    
    for product in products:
        if product in query.lower():
            product_name=product
            last_product = product
            break
        
        
    if product_name is None :
        product_name = last_product
        
    if intent =="price":
        if product_name:
            print("Chatbot:",products[product_name]["price"])
        else :
            print("Chatbot: Please the product name ")
            
    elif intent == "product_details":

        if product_name:
            print("Chatbot :", products[product_name]["details"])
        else:
            print("Chatbot : Please provide the product name.")

    elif intent == "availability":

        if product_name:
            print("Chatbot :", products[product_name]["stock"])
        else:
            print("Chatbot : Please provide the product name.")
            
    elif intent == "tracking":
        order_found = False
        for order_id in orders:
            if order_id in query:
                print("Chatbot :", orders[order_id])
                order_found = True
                break

        if not order_found:
            print("Chatbot : Please enter a valid Order ID.")
            
    elif intent == "offers":

        print("Current Offers:")

        for offer in offers:
            print("-", offer)

    elif intent == "comparison":
        names = []
        for product in products:
            if product in query.lower():
                names.append(product)
        if len(names) == 2:
            p1 = products[names[0]]
            p2 = products[names[1]]

            print("\nComparison")
            print("---------------------------")
            print(names[0], "vs", names[1])
            print("---------------------------")

            print("Price:")
            print(names[0], ":", p1["price"])
            print(names[1], ":", p2["price"])

            print()

            print("Stock:")
            print(names[0], ":", p1["stock"])
            print(names[1], ":", p2["stock"])

            print()

            print("Details:")
            print(names[0], ":", p1["details"])
            print(names[1], ":", p2["details"])

        else:
            print("Chatbot : Please mention two product names.")

    else:
        print("Chatbot :", responses.get(intent, responses["general"]))