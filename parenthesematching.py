from arraystack import Stack

def check(string_input):
    oStack = Stack()
    dict_letter = {"(" : [0, 0], "[" : [0, 1], "{" : [0, 2], ")" : [1, 0], "]" : [1, 1], "}" : [1, 2], }
    for letter in string_input:
        if dict_letter[letter][0] == 0:
            oStack.push(letter)
        else:
            if oStack.is_empty():
                return False
            elif dict_letter[oStack.top()][1] != dict_letter[letter][1]:
                return False
            else:
                oStack.pop()
    return oStack.is_empty()

string_input = input()
print(check(string_input))

