def isPalindrome(a):
      return a == a [:: -1]

print("Es un palindromo??-(type quit to exit).")


a = ""
b = ""

while True:
    print()
    a = input ("Por favor ingresa una palabra:")
    b = isPalindrome(a)

    if a == "quit":
      break
    
    if b and a != "":
        print()
        print(a.upper()+ "Es un palindromo.")
     

    if not b: 
        print()
        print(a.upper()+ "No es un palindromo.")
           
  
print("\nHasta luego.")