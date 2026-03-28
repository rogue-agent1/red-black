#!/usr/bin/env python3
"""red_black - Red-black tree with insert and search."""
import sys
RED, BLACK = True, False
class Node:
    def __init__(self, key, color=RED):
        self.key=key; self.color=color; self.left=self.right=self.parent=None
class RBTree:
    def __init__(self): self.NIL=Node(None, BLACK); self.root=self.NIL
    def insert(self, key):
        z=Node(key); z.left=z.right=self.NIL; y=None; x=self.root
        while x!=self.NIL:
            y=x; x=x.left if key<x.key else x.right
        z.parent=y
        if not y: self.root=z
        elif key<y.key: y.left=z
        else: y.right=z
        self._fix(z)
    def _fix(self, z):
        while z.parent and z.parent.color==RED:
            if z.parent==z.parent.parent.left:
                u=z.parent.parent.right
                if u.color==RED:
                    z.parent.color=u.color=BLACK; z.parent.parent.color=RED; z=z.parent.parent
                else:
                    if z==z.parent.right: z=z.parent; self._left_rotate(z)
                    z.parent.color=BLACK; z.parent.parent.color=RED; self._right_rotate(z.parent.parent)
            else:
                u=z.parent.parent.left
                if u.color==RED:
                    z.parent.color=u.color=BLACK; z.parent.parent.color=RED; z=z.parent.parent
                else:
                    if z==z.parent.left: z=z.parent; self._right_rotate(z)
                    z.parent.color=BLACK; z.parent.parent.color=RED; self._left_rotate(z.parent.parent)
        self.root.color=BLACK
    def _left_rotate(self, x):
        y=x.right; x.right=y.left
        if y.left!=self.NIL: y.left.parent=x
        y.parent=x.parent
        if not x.parent: self.root=y
        elif x==x.parent.left: x.parent.left=y
        else: x.parent.right=y
        y.left=x; x.parent=y
    def _right_rotate(self, y):
        x=y.left; y.left=x.right
        if x.right!=self.NIL: x.right.parent=y
        x.parent=y.parent
        if not y.parent: self.root=x
        elif y==y.parent.right: y.parent.right=x
        else: y.parent.left=x
        x.right=y; y.parent=x
    def inorder(self, n=None):
        if n is None: n=self.root
        if n==self.NIL: return []
        return self.inorder(n.left)+[(n.key,"R" if n.color==RED else "B")]+self.inorder(n.right)
if __name__=="__main__":
    t=RBTree()
    nums=[7,3,18,10,22,8,11,26,2,6,13]
    for x in nums: t.insert(x)
    print(f"Inserted: {nums}"); print("Inorder:", [(k,c) for k,c in t.inorder()])
