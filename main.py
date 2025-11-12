import pandas as pd

# Step 1: Load your CSV file
data = pd.read_csv("menstrual_data.csv")

# Step 2: Chat loop
print("🤖 Menstrual Health Chatbot. Type 'exit' to quit.\n")

while True:
    query = input("You: ")
    if query.lower() == "exit":
        break

    # Step 3: Find best-matching question
    match = None
    for i, row in data.iterrows():
        if any(word in row["question"].lower() for word in query.lower().split()):
            match = row
            break

    # Step 4: Respond
    if match is not None:
        print("Bot:", match["answer"])
    else:
        print("Bot: Sorry, I don't have information on that yet.")
