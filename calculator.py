# -*- coding: utf-8 -*-
"""
Created on Thu Nov 13 16:48:51 2025

@author: PC1
"""

def calculator():

    res =0
    while True:
        n1 = int(input("Enter first number:"))
        n2 = int(input("Enter second number: "))
        op = input("Chosse operation, +-/*: ")
        match op:
            case op if op == '+':
                    res = n1+n2
            case op if op == '-':
                    res = n1-n2
            case op if op =='*':
                    res = n1*n2
            case op if op == "/":
                if n2 ==0:
                    print("cant divide by 0.")
                    res = "Error.."
                else:
                    res = n1/n2
        print(res)
        con= input("would you like to continue,y for 'Yes' and n for 'No'.")
        if con == 'y':
           continue
        else:
           break
result = calculator()
print(result)
# the if case inside case could be removed and even better works but i wanted to run initial program
            