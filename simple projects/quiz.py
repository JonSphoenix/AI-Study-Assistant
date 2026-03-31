

#need to ask the user question 
#get user input
#check if user gave the correct answer
#give results whether its correct or not 

questions = [
    {'question':'what is 4+4?', 'answer': '4'},
    {'question':'what is capital of france? ', 'answer':'paris'},
    {'question':'what is capital of USA?', 'answer': 'washington'}
]
questions_count = 0
 
for q in questions:
    user_input = input(q['question'] + '').lower()
    if user_input == q['answer']:
        print('correct answer')
        questions_count = questions_count + 1
        
    else:
        print(f'correct answer was {q["answer"]}')
        
print(f'score: {questions_count}/{len(questions)}')