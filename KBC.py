questions=[
    ["write language was used to create facebook?","Python","French","Javascript","php","None",4],
    ["who created Python?","dennis ritchie","Gudio van rossum","james gosling", "abc","none",2  ],  
    ["what dose HTML stands?", "hyper text markup langugage","French","Javascript","None" ,1    ],
    ["which language was used to create facebook?","Python","French","Javascript","php",4],
    ["which language was used to create facebook?","Python","French","Javascript","php","None"],
    ["write language was used to create facebook?","Python","French","Javascript","php","None"],
    ["which language was used to create facebook?","Python","French","Javascript","php","None"]
]

levels= [1000, 2000, 3000, 4000, 6000, 8000,9000]
money= 0
for i in range(0,len(questions)):
    question= questions[i]

    print(f"\n question for Rs. {levels[i]}\n")
    print(question[0])
    print(f"1.{question[1]}   2.{question[2]}")
    print(f"3.{question[3]}   4.{question[4]}")

    reply=int(input("enter your answer with the option nu,bers only"))

    if reply==question[-1]:
        print(f"correct answer, you have won Rs.{levels[i]}" )
        money=levels[i]
        
        if i==2:
            money= 3000
        elif i==4:
            money= 10000
        elif i==6:
             money=30000
    else:
        print("wrong answer! you have won nothing")
        break
    print(f" you have won Rs.{money}")


                   



