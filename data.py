
def data():
    malla_datos = {
        "cont1": {
            "nombre": "Contabilidad I",
            "anio": 1,
            "cuatrimestre": 1,
            "correlativas": []
        },
        "adm": {
            "nombre": "Administración",
            "anio": 1,
            "cuatrimestre": 1,
            "correlativas": []
        },
        "iayc": {
            "nombre": "Integración, Ambientación y Comunicación",
            "anio": 1,
            "cuatrimestre": 1,
            "correlativas": []
        },
        "mk": {
            "nombre": "Marketing",
            "anio": 1,
            "cuatrimestre": 1,
            "correlativas": []
        },
        "intro_p": {
            "nombre": "Introducción a la Programación",
            "anio": 1,
            "cuatrimestre": 1,
            "correlativas": []
        },
        "am1": {
            "nombre": "Análisis Matemático I",
            "anio": 1,
            "cuatrimestre": 2,
            "correlativas": []
        },
        "ddoyp": {
            "nombre": "Diseño de Organizaciones y Procesos",
            "anio": 1,
            "cuatrimestre": 2,
            "correlativas": ["adm"]
        },
        "admrrhh": {
            "nombre": "Administración de RRHH",
            "anio": 1,
            "cuatrimestre": 2,
            "correlativas": ["adm"]
        },
        "mkd": {
            "nombre": "Marketing Digital",
            "anio": 1,
            "cuatrimestre": 2,
            "correlativas": ["mk"]
        },
        "eb": {
            "nombre": "E-Business",
            "anio": 1,
            "cuatrimestre": 2,
            "correlativas": []
        },
        "micro": {
            "nombre": "Microeconomía",
            "anio": 2,
            "cuatrimestre": 1,
            "correlativas": ["cont1"]
        },
        "est1": {
            "nombre": "Estadística I",
            "anio": 2,
            "cuatrimestre": 1,
            "correlativas": ["am1"]
        },
        "cont2": {
            "nombre": "Contabilidad II",
            "anio": 2,
            "cuatrimestre": 1,
            "correlativas": ["cont1"]
        },
        "eddya": {
            "nombre": "Estructura de Datos y Algoritmos",
            "anio": 2,
            "cuatrimestre": 1,
            "correlativas": ["am1"]
        },
        "bdd": {
            "nombre": "Bases de Datos",
            "anio": 2,
            "cuatrimestre": 1,
            "correlativas": ["am1"]
        },
        "sidi": {
            "nombre": "Sistemas Integrados de Información",
            "anio": 2,
            "cuatrimestre": 2,
            "correlativas": ["intro_p"]
        },
        "am2":{
            "nombre": "Análisis Matemático II",
            "anio": 2,
            "cuatrimestre": 2,
            "correlativas": ["am1"]
        },
        "macro":{
            "nombre": "Macroeconomía",
            "anio": 2,
            "cuatrimestre": 2,
            "correlativas": ["micro"]
        },
        "aid":{
            "nombre": "Análisis de la Información y las Decisiones",
            "anio": 2,
            "cuatrimestre": 2,
            "correlativas": ["est1"]
        },
        "cd":{
            "nombre": "Cultura Digital",
            "anio": 2,
            "cuatrimestre": 2,
            "correlativas": []
        },
        "cyni":{
            "nombre": "Comercio y Negocios Internacionales",
            "anio": 3,
            "cuatrimestre": 1,
            "correlativas": ["mk", "mkd"]
        },
        "dA":{
            "nombre": "Derecho A",
            "anio": 3,
            "cuatrimestre": 1,
            "correlativas": []
        },
        "ct":{
            "nombre": "Costos",
            "anio": 3,
            "cuatrimestre": 1,
            "correlativas": ["cont1", "cont2", "micro", "macro"]
        },
        "bigd":{
            "nombre": "Big Data y Analytics",
            "anio": 3,
            "cuatrimestre": 1,
            "correlativas": ["aid", "bdd", "eddya"]
        },
        "vdd":{
            "nombre": "Visualización de Datos",
            "anio": 3,
            "cuatrimestre": 1,
            "correlativas": ["aid", "bdd", "eddya"]
        },
        "lyn":{
            "nombre": "Liderazgo y Negociación",
            "anio": 3,
            "cuatrimestre": 2,
            "correlativas": ["iayc"]
        },
        "est2":{
            "nombre": "Estadística II",
            "anio": 3,
            "cuatrimestre": 2,
            "correlativas": ["est1"]
        },
        "fund_e":{
            "nombre": "Fundamentos de Estrategia",
            "anio": 3,
            "cuatrimestre": 2,
            "correlativas": []
        },
        "prod_s":{
            "nombre": "Producción y Servicios",
            "anio": 3,
            "cuatrimestre": 2,
            "correlativas": ["sidi", "intro_p"]
        },
        "fund_ds":{
            "nombre": "Fundamentos de Data Science",
            "anio": 3,
            "cuatrimestre": 2,
            "correlativas": ["bigd", "vdd"]
        },
        "mf":{
            "nombre": "Matemática Financiera",
            "anio": 4,
            "cuatrimestre": 1,
            "correlativas": ["ct"]
        },
        "ent":{
            "nombre": "Entrepreneurship",
            "anio": 4,
            "cuatrimestre": 1,
            "correlativas": ["fund_e"]
        },
        "dB":{
            "nombre": "Derecho B",
            "anio": 4,
            "cuatrimestre": 1,
            "correlativas": ["dA"]
        },
        "el1":{
            "nombre": "Electiva I",
            "anio": 4,
            "cuatrimestre": 1,
            "correlativas": []
        },
        "fund_ml":{
            "nombre": "Fundamentos de Machine Learning",
            "anio": 4,
            "cuatrimestre": 1,
            "correlativas": ["fund_ds"]
        },
        "ej_adm":{
            "nombre": "Ejercicio Profesional de la Administración",
            "anio": 4,
            "cuatrimestre": 2,
            "correlativas": ["ent"]
        },
        "imp":{
            "nombre": "Impuestos",
            "anio": 4,
            "cuatrimestre": 2,
            "correlativas": ["mf", "dB"]
        },
        "fde":{
            "nombre": "Finanzas de Empresas",
            "anio": 4,
            "cuatrimestre": 2,
            "correlativas": ["mf"]
        },
        "el2":{
            "nombre": "Electiva II",
            "anio": 4,
            "cuatrimestre": 2,
            "correlativas": []
        },
        "el_cg":{
            "nombre": "Electiva de Cultura General",
            "anio": 4,
            "cuatrimestre": 2,
            "correlativas": ["cd"]
        }
    }
    return malla_datos

class Materia:
    def __init__(self, codigo, nombre, anio, cuatrimestre, correlativas):
        self.codigo = codigo
        self.nombre = nombre
        self.anio = anio
        self.cuatrimestre = cuatrimestre
        self.correlativas = correlativas  # lista de códigos
        self.aprobada = False
        self.desbloqueada = False

    def puede_cursar(self, materias_dict):
        return all(materias_dict[cod].aprobada for cod in self.correlativas)

"""
materias = {}

for codigo, datos in malla_datos.items():
    materias[codigo] = Materia(
        codigo=codigo,
        nombre=datos["nombre"],
        anio=datos["anio"],
        cuatrimestre=datos["cuatrimestre"],
        correlativas=datos["correlativas"]
    )
    if datos["correlativas"] == []:
        materias[codigo].desbloqueada = True

for anio in range(1, 5):
    for cuat in [1, 2]:
        print(f"\n{anio}º año, {cuat}º cuatrimestre:")
        for mat in materias.values():
            if mat.anio == anio and mat.cuatrimestre == cuat:
                estado = "✅" if mat.aprobada else "🔓" if mat.desbloqueada else "🔒"
                print(f"{estado} {mat.nombre}")

"""