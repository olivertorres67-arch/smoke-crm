# smoke-crm[README.md](https://github.com/user-attachments/files/23687019/README.md)
# Smoke CRM

Sistema CRM empresarial desarrollado en Django, con módulos para gestión completa de clientes, ventas, agenda, usuarios (con control de acceso a módulos), autenticación, reportes, facturación, nómina, cuentas por cobrar/pagar, notas de débito/crédito, préstamos a empleados, productos, inventario, cierres de caja/mes, pizarra informativa y gestión documental.

## Instalación rápida

1. **Clona el repositorio:**
   ```
   git clone https://github.com/olivertorres67-arch/smoke-crm.git
   cd smoke-crm
   ```

2. **Crea un entorno virtual (opcional pero recomendado):**
   ```
   python -m venv venv
   source venv/bin/activate  # En Windows: venv\Scripts\activate
   ```

3. **Instala las dependencias:**
   ```
   pip install -r requirements.txt
   ```

4. **Inicia el proyecto:**
   ```
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py runserver
   ```

5. **Accede a la administración:**  
   http://localhost:8000/admin

## Módulos incluidos

- Usuarios (roles, control acceso a módulos)
- Clientes y ventas
- Agenda y reuniones
- Facturación y notas de crédito/débito
- Nómina, préstamos y adelantos empleados
- Cuentas por cobrar y por pagar
- Productos e inventario
- Cierres y arqueo de caja, cierre de mes
- Pizarra informativa
- Gestión documental (carga y descarga de archivos normativos)

## Expansión

Cada app incluye modelos y rutas iniciales para facilitar la extensión. Puedes crear vistas, serializers y tests en cada módulo.

---
