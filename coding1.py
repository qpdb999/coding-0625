stack = []
stack.append(10)
stack.append(20)
stack.append(30)

print(stack)
print(stack.pop())

queue = []
queue.append(10)
queue.append(20)
queue.append(30)

print(queue)
print(queue.pop(0))

# 문제 list.pop(0)은 느리다
# 뒤에 데이터를 전부 한 칸씩 이동해야 해서 느리다
# 데이터가 많아질수록 매우 느려짐

from collections import deque
#collections 안에서 deque 가져오기

q = deque()
#빈 deque(큐)를 만들고 그걸 q 변수에 저장한다
print(q) #deque([])

q.append(100)
q.append(200)
q.append(300)
q.append(400)

print(q)
print(q.popleft()) #100

#31~36
#자료구조            먼저 나가는 것
#스택 : 마지막 데이터가 먼저 나감(LIF0구조)
#큐 : 처음 데이터가 먼저나감(FLF0구조)
#스택의 예시 : 뒤로가기 , 실행취소 , 함수호출
#큐의 예시 : 대기열 , 프린트 작업 , 서버 요청 처리

from collections import deque

queue = deque()

queue.append(10)
queue.append(20)
queue.append(30)

print("현재 큐:" , queue)

x = queue.popleft()

print("꺼낸 값:" , x)
print("현재 큐:" , queue)

x = queue.popleft()

print("꺼낸 값:" , x)
print("현재 큐:" , queue)