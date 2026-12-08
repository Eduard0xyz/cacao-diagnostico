# Diagnóstico de Enfermedades de la Mazorca de Cacao

Aplicación web local (Python + Flask) que usa un modelo **YOLOv8 de clasificación** entrenado por mí para diagnosticar una foto de mazorca de cacao como:

- **Sana** (`healthy`)
- **Pudrición negra** (`black_pod_rot`)
- **Barrenador de la mazorca** (`pod_borer`)

Además del diagnóstico, muestra el porcentaje de cada clase y una recomendación de manejo.

Curso: Inteligencia Artificial – Universidad de Huánuco.

## Estructura

```
cacao-diagnostico/
├── app.py              ← servidor Flask + modelo
├── best.pt             ← modelo entrenado
├── requirements.txt
└── templates/
    └── index.html      ← página web (PC y celular)
```

## Instalación (Windows)

```
python -m venv env
env\Scripts\activate
pip install -r requirements.txt
```

## Ejecutar

```
env\Scripts\activate
python app.py
```

Al iniciar, la consola muestra las dos direcciones:

```
En esta computadora abre:  http://localhost:5000
En el celular (misma red) abre:  http://192.168.x.x:5000
```

## Usar en la computadora

Abre `http://localhost:5000`. Puedes:

- **Subir foto** de una mazorca.
- **Cámara en vivo** para analizar con la webcam.

## Usar en el celular

1. El celular y la computadora deben estar en la **misma red WiFi**.
2. En el celular abre la dirección `http://192.168.x.x:5000` que mostró la consola.
3. Toca **Tomar foto** → se abre la cámara → toma la foto y sale el diagnóstico.

> En el celular el botón **Cámara en vivo** no aparece porque el navegador solo la permite con HTTPS. Por eso se usa **Tomar foto**.

### Si el celular no carga la página

- La primera vez que corres `app.py`, Windows pregunta por el firewall: dale **Permitir acceso** (redes privadas).
- Algunas redes WiFi (por ejemplo, la de la universidad) bloquean la conexión entre dispositivos. En ese caso activa el **punto de acceso (hotspot) del celular**, conecta la computadora a ese hotspot, vuelve a correr `python app.py` y usa la nueva dirección que muestre.
