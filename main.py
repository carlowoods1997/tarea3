#Creacion de la clase
class Videojuego:
    #definir atributos
    def __init__(self,titulo,genero,precio):
        self.titulo = titulo
        self.genero = genero
        self.precio = precio
        #metodos
    def mostrar_info(self):
        print(f"Juego: {self.titulo} | Género {self.genero} | Precio: $ {self.precio}")
    def aplicar_descuento(self, porcentaje):
        descuento = self.precio * (porcentaje/ 100)
        self.precio-= descuento
        print(f"se aplico un descuento: {porcentaje} % a {self.titulo}")
class Videojuegodigital(Videojuego):
    def __init__(self,titulo,genero,precio,tamaño_gb):
        #se usa super()para heredar  los atributos de la clase base
        super().__init__(titulo,genero,precio)
        self.tamaño_gb= tamaño_gb

    def mostrar_info(self):
        super().mostrar_info()
        print(f"Formato: Digital / Tamaño: {self.tamaño_gb}GB")

class Videojuegofisico(Videojuego):
    def __init__(self,titulo,genero,precio,condicion_del_producto):
        super().__init__(titulo,genero,precio)
        self.condicion_del_producto = condicion_del_producto
    def mostrar_info(self):
        super().mostrar_info()
        print(f"Formato: Fisico / Condicion: {self.condicion_del_producto}")

    print("---Catalago de videojuegos con herencia---")

#instanciación de subclases
Juego_digital=Videojuegodigital("Elden Ring","RPG",60,50)
Juego_fisico=Videojuegofisico("Silent Hill F","SH",40,"Usado/sellado")


    #Instanciación
juego1=Videojuego("Elden Ring","Rpg", 60)
juego2=Videojuego("Silent Hill F","SH", 40)

    #metodos
print("Catalogo de juegos")
juego1.mostrar_info()
juego2.mostrar_info()
Juego_digital.mostrar_info()
Juego_fisico.mostrar_info()



print("Ofertas por el buen fin")
juego1.aplicar_descuento(10)  #se aplica el 10% de descuento
juego1.mostrar_info() #Verificamos el nuevo precio
#fin
