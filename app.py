from flask import Flask, render_template, request, redirect
import urllib.parse
from datetime import datetime

app = Flask(__name__)

# 1. Catálogo Extendido
menu_delivery = [
    {"id": 1, "nombre": "Mondongo Chuquisaqueño", "precio": 35, "categoria": "Plato Fuerte", "imagen": "https://images.unsplash.com/photo-1544025162-811114bd4b5a?w=500"},
    {"id": 2, "nombre": "Chorizo Chuquisaqueño", "precio": 30, "categoria": "Plato Fuerte", "imagen": "https://images.unsplash.com/photo-1634509170362-7e04f0d36cfa?w=500"},
    {"id": 3, "nombre": "Salteña de Carne", "precio": 8, "categoria": "Snack", "imagen": "https://images.unsplash.com/photo-1626200419188-f1523a6c009b?w=500"},
    {"id": 4, "nombre": "Hamburguesa Doble", "precio": 45, "categoria": "Comida Rápida", "imagen": "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=500"},
    {"id": 5, "nombre": "Pizza Pepperoni", "precio": 70, "categoria": "Comida Rápida", "imagen": "https://images.unsplash.com/photo-1628840042765-356cda07504e?w=500"},
    {"id": 6, "nombre": "Refresco de Mocochinchi", "precio": 5, "categoria": "Bebidas", "imagen": "https://images.unsplash.com/photo-1513558161293-cdaf765ed2fd?w=500"}
]

# 2. Base de datos en memoria pre-cargada
registro_pedidos = [
    {"hora": "10:15:22", "cliente": "Juan Pérez", "celular": "69647050", "producto": "Salteña de Carne", "total": 8}
]

# --- RUTAS DE NAVEGACIÓN ---

@app.route('/')
def inicio():
    # Solo mostramos los primeros 3 productos en el inicio como "Destacados"
    productos_destacados = menu_delivery[:3]
    return render_template('index.html', productos=productos_destacados)

@app.route('/productos')
def pagina_productos():
    # Mostramos TODO el catálogo
    return render_template('productos.html', productos=menu_delivery)

@app.route('/contacto')
def pagina_contacto():
    return render_template('contacto.html')

# --- RUTA DE PROCESAMIENTO ---

@app.route('/orden', methods=['POST'])
def procesar_orden():
    nombre_cliente = request.form.get('nombre')
    apellido_cliente = request.form.get('apellido')
    celular_cliente = request.form.get('celular')
    producto_id = int(request.form.get('producto'))
    
    producto_elegido = next((item for item in menu_delivery if item["id"] == producto_id), None)
    
    # Guardamos el nuevo pedido
    hora_actual = datetime.now().strftime("%H:%M:%S")
    registro_pedidos.append({
        "cliente": f"{nombre_cliente} {apellido_cliente}",
        "celular": celular_cliente,
        "producto": producto_elegido['nombre'],
        "total": producto_elegido['precio'],
        "hora": hora_actual
    })
    
    # Formateamos mensaje de WhatsApp
    mensaje = f"¡Hola! Soy {nombre_cliente} {apellido_cliente}. Mi celular es {celular_cliente}. Quiero realizar el siguiente pedido:\n\n"
    mensaje += f"🍽️ *Producto:* {producto_elegido['nombre']}\n"
    mensaje += f"💵 *Total a pagar:* {producto_elegido['precio']} Bs.\n\n"
    mensaje += "Por favor, confírmenme el tiempo de entrega."
    
    mensaje_codificado = urllib.parse.quote(mensaje)
    enlace_whatsapp = f"https://wa.me/59100000000?text={mensaje_codificado}"
    
    return redirect(enlace_whatsapp)

# --- PANEL ADMINISTRADOR ---

@app.route('/admin')
def panel_admin():
    html_admin = """
    <body style='font-family: Arial; padding: 20px; background: #1e272e; color: white;'>
        <div style='max-width: 900px; margin: auto;'>
            <h1 style='color: #ff4f4f;'>📊 Panel de Control - Delivery</h1>
            <table border='1' style='width: 100%; border-collapse: collapse; text-align: left; background: #485460;'>
                <tr style='background: #ff4f4f; color: white;'>
                    <th style='padding: 12px;'>Hora</th>
                    <th style='padding: 12px;'>Cliente</th>
                    <th style='padding: 12px;'>Celular</th>
                    <th style='padding: 12px;'>Producto</th>
                    <th style='padding: 12px;'>Total (Bs.)</th>
                </tr>
    """
    total_ingresos = 0
    for pedido in reversed(registro_pedidos):
        total_ingresos += pedido['total']
        html_admin += f"""
        <tr>
            <td style='padding: 10px; border-bottom: 1px solid #808e9b;'>{pedido['hora']}</td>
            <td style='padding: 10px; border-bottom: 1px solid #808e9b;'>{pedido['cliente']}</td>
            <td style='padding: 10px; border-bottom: 1px solid #808e9b;'>{pedido['celular']}</td>
            <td style='padding: 10px; border-bottom: 1px solid #808e9b;'>{pedido['producto']}</td>
            <td style='padding: 10px; border-bottom: 1px solid #808e9b; font-weight: bold; color: #0be881;'>{pedido['total']} Bs.</td>
        </tr>
        """
    html_admin += f"</table><h2 style='text-align: right; color: #0be881;'>Total Ingresos: {total_ingresos} Bs.</h2><br><a href='/' style='color: #ff4f4f; font-weight: bold;'>⬅ Volver a la tienda</a></div></body>"
    return html_admin

if __name__ == '__main__':
    app.run(debug=True, port=5000)