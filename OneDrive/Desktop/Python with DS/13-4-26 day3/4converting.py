words = {
    'one':1, 'two':2, 'three':3, 'four':4, 'five':5,
    'six':6, 'seven':7, 'eight':8, 'nine':9,
    'ten':10, 'twenty':20, 'thirty':30, 'forty':40,
    'fifty':50, 'sixty':60, 'seventy':70,
    'eighty':80, 'ninety':90,
    'hundred':100, 'thousand':1000,
    'lakh':100000, 'crore':10000000
}

inputStr = "fifty eight crore ninety seven lakh thirty four thousand twenty one"  #input("enter number in words:").lower()
words_list = inputStr.split()

result = 0
temp = 0

for word in words_list:    #if word not in words:   print("invaild word:", word)   exit()
    val = words[word]

    if val < 100:
        temp += val

    elif val == 100:
        temp *= val

    else:  # thousand, lakh, crore
        temp *= val
        result += temp
        temp = 0

result += temp

print(result)     #print("Number:", result)