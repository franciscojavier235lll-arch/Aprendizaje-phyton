total = float(input("ingrese el total de la compra "))
if total > 1000:
    descuento = total * .10
    print("total original: ", total)
    print("descuento: ", descuento)
    print("total con descuento: ", total - descuento)
else:
    print("Su compra no cuenta con descuento")