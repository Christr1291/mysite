from django.db import models

class Direccion(models.Model):
    calle = models.CharField(max_length=100)
    numero_exterior = models.CharField(max_length=20, default='')
    ciudad = models.CharField(max_length=100)
    estado = models.CharField(max_length=100)
    pais = models.CharField(max_length=100)
    codigo_postal = models.CharField(max_length=10)
    referencia = models.CharField(max_length=200)

    def __str__(self):
        return f"{self.calle} {self.numero_exterior}, {self.ciudad}"

class Cliente(models.Model):
    nombre = models.CharField(max_length=100)
    apellidos = models.CharField(max_length=100)
    correo = models.EmailField(max_length=200)
    telefono = models.CharField(max_length=20)
    direccion = models.ForeignKey(Direccion, on_delete=models.CASCADE)
    fecha_registro = models.DateField(auto_now_add=True)
    tipo_cliente = models.CharField(max_length=50, default='Minorista')

    def __str__(self):
        return f"{self.nombre} {self.apellidos}"

class Proveedor(models.Model):
    nombre = models.CharField(max_length=100)
    contacto = models.CharField(max_length=100)
    telefono = models.CharField(max_length=20)
    correo = models.EmailField(max_length=100)
    direccion = models.CharField(max_length=150)
    pais = models.CharField(max_length=50)
    rfc = models.CharField(max_length=13, default='')

    def __str__(self):
        return self.nombre

class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.CharField(max_length=500)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField()
    id_prod = models.IntegerField()
    categoria = models.CharField(max_length=100, default='')
    nombre_proveedor = models.ForeignKey(Proveedor, on_delete=models.CASCADE)

    def __str__(self):
        return self.nombre

class Factura(models.Model):
    fecha = models.DateField(null=True)
    total = models.DecimalField(max_digits=10, decimal_places=2)
    metodo_pago = models.CharField(max_length=50)
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    empleado = models.CharField(max_length=100)
    nombre_producto = models.ForeignKey(Producto, on_delete=models.CASCADE)

    def __str__(self):
        return f"Factura {self.id} para {self.cliente}"

class Inventario(models.Model):
    stock = models.IntegerField()
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)
    ubicacion_almacen = models.CharField(max_length=50)
    ultima_actualizacion = models.DateTimeField(auto_now=True)
    estado_stock = models.CharField(max_length=20)
    responsable_nombre = models.CharField(max_length=100, default='sin asignar')
    notas = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Inventario de {self.producto.nombre}"
