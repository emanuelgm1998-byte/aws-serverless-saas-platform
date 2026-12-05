![AWS Serverless SaaS Platform, serie AWS 04/07](assets/banner.png)

# AWS Serverless SaaS Platform

**Build Without Servers. Scale With Demand.**

AWS Architecture Series 04/07 · Arquitectura V3 · Versión objetivo 1.0.0 · [English](README.md)

Arquitectura serverless para construir APIs autenticadas, espacios SaaS multi-tenant y trabajos asíncronos en la cuenta AWS del comprador. Integra entrega privada del frontend, identidad con Cognito, autorización de tenant en la aplicación y cinco stacks independientes.

[Guía de arquitectura](docs/GUIA-ARQUITECTURA.es.md) · [14 diagramas](architecture/diagrams/README.md) · [Validación](VALIDATION.md)

## Valor empresarial

Los equipos SaaS suelen construir identidad, datos, entrega frontend y eventos por separado. Esta arquitectura establece contratos comunes para revisar aislamiento, propiedad de recursos, recuperación y costos antes del despliegue. El producto objetivo permite reemplazar la aplicación de referencia por la lógica del comprador.

## Arquitectura

![Arquitectura AWS propuesta](architecture/diagrams/high-level.png)

CloudFront entrega el frontend React desde S3 privado mediante OAC. API Gateway valida la identidad y Lambda verifica membresía, rol y propiedad antes de acceder a DynamoDB. Professional y Enterprise añaden outbox transaccional, EventBridge, SQS y workers idempotentes.

Cognito participa en el inicio de sesión con Authorization Code y PKCE. Las operaciones de negocio verifican el contexto de tenant en el backend. [Decisiones](ARCHITECTURE-DECISIONS.md) · [Modelo de amenazas](architecture/threat-model/README.md)

## Aislamiento multi-tenant

Pool comparte infraestructura. Cada operación consulta una membresía autorizada y el estado del tenant. Los roles se controlan en el backend. CRUD, administración, paginación y eventos deben respetar la misma frontera. El administrador de plataforma dispone de operaciones específicas para el ciclo de vida.

![Aislamiento por tenant](architecture/diagrams/multi-tenant-isolation.svg)

## Tecnología y stacks

La implementación objetivo utiliza React, TypeScript, Vite, Python, Terraform, Cognito, Lambda, DynamoDB, CloudFront, EventBridge y SQS. Los cinco stacks separan Bootstrap, Foundation, Identity/Data, Application y Edge/Delivery. [Contratos de entradas y salidas](docs/STACK-CONTRACTS.md)

## Perfiles

| Perfil | Alcance previsto |
| --- | --- |
| Starter | API autenticada, CRUD por tenant, frontend privado y observabilidad básica |
| Professional | Starter más eventos, colas, workers y operación ampliada |
| Enterprise | Professional más gobierno por entorno y controles seleccionados explícitamente |

Los tres perfiles incluyen autorización y aislamiento. WAF, KMS administrado por el cliente, dominios y PITR requieren selección explícita. [Perfiles](docs/PROFILES.md)

## Inicio rápido

Con Python 3.10 o posterior, desde la raíz del repositorio.

```bash
python scripts/validate.py
python scripts/package.py
```

Estos comandos comprueban la arquitectura y empaquetan sus fuentes con SHA-256. [Guía rápida](QUICKSTART.md)

## Configuración y aplicación de referencia

El [esquema](config/schema.json), el [ejemplo YAML](config/platform.example.yaml) y los [perfiles](profiles/) definen valores seguros. La aplicación prevista incluye login, selección de tenant, CRUD, membresías y estado de trabajos. El sandbox, frontend, backend y CLI de producto permanecen pendientes de implementación.

## Seguridad, confiabilidad y costos

S3 privado, TLS, IAM por responsabilidad y permisos por tenant forman la base del diseño. Se conserva el alcance explícito de WAF frente al acceso directo al origen. Las escrituras condicionales, el outbox y las DLQ abordan conflictos y fallos parciales. La observabilidad incluye latencia, errores, throttling y antigüedad de mensajes.

[Seguridad](SECURITY.md) · [Operación](docs/OPERATIONS.md) · [Modelo de costos](COST-ESTIMATION.md) · [Seis pilares Well-Architected](docs/WELL-ARCHITECTED.md)

## Navegación del repositorio

| Ruta | Contenido |
| --- | --- |
| [architecture](architecture/) | Diseño, diagramas editables y amenazas |
| [config](config/) y [profiles](profiles/) | Contratos de configuración |
| [contracts](contracts/) | Esquema de eventos |
| [docs](docs/) | Datos, stacks, operación y despliegue futuro |
| [scripts](scripts/) | Validación local y paquete reproducible |

## Estado de entrega

**ESPECIFICACIÓN DE ARQUITECTURA PUBLICADA**

Esta edición entrega diseño, recursos visuales y contratos. La infraestructura Terraform, la aplicación SaaS, el CLI completo, los escaneos y la instalación comercial verificable permanecen pendientes. Los diagramas representan la arquitectura objetivo. La integración real en AWS está pendiente de prueba.

[Estado de implementación](IMPLEMENTATION-STATUS.md) · [Resultados reales](VALIDATION.md) · [Informe de ingeniería](FINAL-ENGINEERING-REPORT.md)

## Distribución comercial

El paquete normaliza orden y metadatos, incorpora inventario de archivos y SHA-256. La licencia definitiva y las condiciones comerciales dependen del propietario. [Alcance](PRODUCT.md) · [Licencia](LICENSE)

## Autor y credenciales

**Emanuel Gonzalez Michea** · [GitHub](https://github.com/emanuelgm1998-byte) · [LinkedIn](https://www.linkedin.com/in/emanuel-gonzalez-michea/)

<a href="https://www.credly.com/badges/c7b45e88-75bf-41cf-9637-da95e00c4543"><img src="assets/aws-developer.png" width="126" height="126" alt="AWS Certified Developer – Associate"></a>
<a href="https://www.credly.com/badges/896d0fff-96f8-4eb8-8428-bc3d9430b7ce"><img src="assets/security-plus.png" width="126" height="126" alt="CompTIA Security+ ce Certification"></a>
