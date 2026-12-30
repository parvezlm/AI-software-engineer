def answer_qns(qns: str) -> str:
    if "angular" in qns.lower():
        return "Angular is a front end framework."
    if "python" in qns.lower():
        return "Python is programming language."
    return "I Don't know the answer"

qns = 'What is angular'
res = answer_qns(qns)
print(res)
