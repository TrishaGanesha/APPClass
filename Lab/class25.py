# tree={
#     'A':{'left':'B','right':'C'},
#     'B':{'left':'D','right':'E'},
#     'C':{'left':None,'right':None},
#     'D':{'left':None,'right':None},
#     'E':{'left':None,'right':None}
# }
# def preorder(node):
#     if node is None:
#         return
#     print(node,end=" ")
#     preorder(tree[node]['left'])
#     preorder(tree[node]['right'])

# def inorder(node):
#     if node is None:
#         return
#     preorder(tree[node]['left'])
#     print(node,end=" ")
#     preorder(tree[node]['right'])

# def postorder(node):
#     if node is None:
#         return
#     preorder(tree[node]['left'])
#     preorder(tree[node]['right'])
#     print(node,end=" ")
# print("preorder")
# preorder('A')
# print("\ninorder")
# inorder('A')
# print("\npostorder")
# postorder('A')

# # preorder
# # A B D E C 
# # inorder
# # B D E A C 
# # postorder
# # B D E C A


# #Binary Tree Representation Using  a Dictionary
# tree={
#     10:{'left':5,'right':15},
#     5:{'left':2,'right':7},
#     15:{'left':None,'right':None},
#     2:{'left':None,'right':None},
#     7:{'left':None,'right':None}
            
# }
# print(tree)


## {10: {'left': 5, 'right': 15}, 5: {'left': 2, 'right': 7}, 15: {'left': None, 'right': None}, 2: {'left': None, 'right': None}, 7: {'left': None, 'right': None}}

# tree=[10,20,30,40,50]

# i=1
# print("Node",tree[i])
# print("Left child",tree[2*i+1])
# print("Right child",tree[2*i-1])
# # Node 20
# # Left child 40
# # Right child 20


# #BFS using Dictionary
# from collections import deque
# def bfs(g,s):
#     visit={s}
#     queue=deque([s])
#     while queue:
#         v=queue.popleft()
#         print(v,end="->")
#         for n in g[v]:
#             if n not in visit:
#                 visit.add(n)
#                 queue.append(n)
# graph={'A':['B','C'],'B':['A','D'],'C':['A','E'],'D':['B'],'E':['C']}
# bfs(graph,'A')
# #A->B->C->D->E->


#BFS using dictionary and queue
