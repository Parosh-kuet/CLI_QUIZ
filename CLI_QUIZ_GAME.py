all_q=[
    "What is the capital of France?",
    "Who wrote 'Hamlet'?",
    "What is 2 + 2?",
    "What is the chemical symbol for water?",
    "Which planet is known as the Red Planet?"
]
all_a=[
    "Paris",
    "Shakespeare",
    "4",
    "H2O",
    "Mars"
]
def quiz(q,a,s):
    s=0
    for i in range(len(q)):
        ask=input(q[i]+" ")
        if ask.strip().lower()==a[i].lower():
            print("Correct!")
            s+=1
        else:
            print(f"Wrong! The correct answer is {a[i]}.")
    return s
sc=0


score=quiz(all_q, all_a,sc)
print(f"\nYou scored {score} out of {len(all_q)}")
    

