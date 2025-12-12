alpha=['a','b','c','d','e','f','g','h','i','j','k','l','m','n',
       'o','p','q','r','s','t','u','v','w','x','y','z']
def encryption(pt,s1):
    text1=""
    for i in pt:
        if i in alpha:
            pos=alpha.index(i)
            npos=(pos+s)%26
            text1 += alpha[npos]
        else:
            text1 += i
    print(f'Here is the encrypt: {text1}')

def decryption(pt,s1):
    plain_text1=""
    for i in pt:
        if i in alpha:
            pos=alpha.index(i)
            npos=(pos-s)%26
            plain_text1 += alpha[npos]
        else:
            plain_text1 += i
    print(f'Here is the decrypt: {plain_text1}')
a1=False
while not a1:
    find=input('encryption or decryption: ')
    a=input('enter a message:')
    s=3
    if find=='encryption':
        encryption(pt=a,s1=s)

    elif find == 'decryption':
        decryption(pt=a,s1=s)
    pl=input('enter yes to continue../ No to exit :')
    if pl=='no':
        a1=True
        print('Have a nice day')
        
