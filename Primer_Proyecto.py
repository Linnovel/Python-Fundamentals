from string import Template

#Print Imprime en la consola
print("Hola 'mundo'")
print("Hola \nmundo")

#String Texto de Python
template = Template("Hello, $name! Welcome to $place")
result = template.substitute(name="Luis", place="Mundo")
print("este es el resultado:", result)
name = "luis"
print(f"Hola mi nombre es : {name}")

#Input
#Pide al usuario ingresar algo en la consola
# input("Dime tu nombre")
# print("tu nombre es: ", input("Dime tu nombre"))


