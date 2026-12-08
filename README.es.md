![AWS Serverless SaaS Platform 04/07 con el grifo dorado](assets/banner.png)

# AWS Serverless SaaS Platform

**Build Without Servers. Scale With Demand.**

Versión objetivo 1.0.0 · Arquitectura V3 · Serie 04/07 · [English](README.md)

Arquitectura SaaS serverless para APIs autenticadas, espacios de trabajo por tenant y procesos asíncronos en la cuenta AWS del comprador. El diseño integra entrega privada del frontend, identidad con Cognito y acceso a datos delimitado por tenant. Cinco contratos de stacks separan infraestructura compartida, identidad y datos persistentes, aplicación y entrega.

Esta edición contiene la especificación, diagramas editables, contratos de configuración y herramientas de validación local. Los recursos Terraform, la aplicación de referencia y el CLI de producto permanecen pendientes de implementación. [Estado de entrega](IMPLEMENTATION-STATUS.md)

## Valor para el equipo

Los equipos SaaS suelen construir autenticación, permisos, almacenamiento y procesos asíncronos por separado. Esta arquitectura define una frontera de acceso común y permite revisar propiedad de recursos, recuperación y costos antes de implementar la aplicación. El comprador conserva el control de su cuenta, entorno y datos.

## Arquitectura

![Entrega privada del frontend, API autenticada y datos por tenant en AWS](architecture/diagrams/high-level.png)

CloudFront entrega el frontend desde S3 privado mediante OAC y dirige las solicitudes de API a API Gateway. Cognito emite tokens de acceso en el flujo de identidad. Lambda verifica membresía, rol y propiedad del recurso antes de acceder a DynamoDB. Los perfiles con eventos incorporan EventBridge, SQS, workers y colas de mensajes fallidos.

Los cinco stacks previstos son Bootstrap, Foundation, Identity/Data, Application y Edge/Delivery. [14 diagramas editables](architecture/diagrams/README.md) · [Decisiones](ARCHITECTURE-DECISIONS.md) · [Contratos de stacks](docs/STACK-CONTRACTS.md)

## Capacidades y perfiles

- **Entrega privada.** S3 con bloqueo de acceso público, CloudFront OAC, HTTPS y rutas SPA que preservan los errores de la API.
- **Identidad y aislamiento.** Cognito con PKCE, tokens verificados y membresías controladas por el backend. Cada operación verifica permisos y propiedad dentro del tenant.
- **Datos y eventos.** Consultas acotadas, paginación validada y versiones optimistas en DynamoDB. Outbox transaccional, SQS y workers idempotentes para los trabajos asíncronos.
- **Operación.** Roles y concurrencia por función, observabilidad, retención y procedimientos de recuperación para código, infraestructura y datos.

| Perfil | Alcance definido |
| --- | --- |
| Starter | API autenticada, CRUD por tenant, frontend privado y observabilidad básica |
| Professional | Starter más eventos, colas, workers y operación ampliada |
| Enterprise | Mismo núcleo, gobierno por entorno y controles seleccionados explícitamente |

Todos los ejemplos comienzan en Development Mode y exigen aislamiento y autorización. WAF y PITR están desactivados por defecto. El diseño permite operación independiente e integración futura mediante contratos de propiedad de recursos compartidos. [Configuración y propiedad](docs/CONFIGURATION.md) · [Perfiles](docs/PROFILES.md)

La aplicación de referencia prevista utiliza React, TypeScript, Vite y Python. Incluye login, selección de tenant, CRUD, administración de miembros y estado de trabajos. El sandbox local utilizará adaptadores de identidad y datos separados de los artefactos cloud. [Guía de arquitectura](docs/GUIA-ARQUITECTURA.es.md)

## Inicio rápido

Desde la raíz del repositorio, utiliza Python 3.10 o posterior para validar la arquitectura y generar el paquete de fuentes.

**Windows PowerShell**

```powershell
python .\scripts\validate.py
python .\scripts\package.py
```

**Linux Bash**

```bash
python3 scripts/validate.py
python3 scripts/package.py
```

El empaquetado genera el ZIP de arquitectura, manifiesto de archivos y checksum SHA-256. La ejecución local se verificó en Windows. La ejecución nativa en Linux sigue pendiente. [Inicio rápido completo](QUICKSTART.md) · [Compatibilidad](COMPATIBILITY.md)

## Mapa del repositorio

| Ruta | Propósito |
| --- | --- |
| [architecture](architecture/) | Especificación, diagramas editables y modelo de amenazas |
| [config](config/) y [profiles](profiles/) | Esquema, ejemplo YAML y contratos de perfiles |
| [contracts](contracts/) | Esquema versionado de eventos |
| [docs](docs/) | Datos, stacks, operación y despliegue futuro |
| [scripts](scripts/) y [tests](tests/) | Validación, empaquetado y pruebas de contratos |

## Seguridad, validación y distribución

El diseño exige identidad verificada y autorización de tenant en todos los perfiles. El acceso directo al origen de la API tiene controles propios, y el alcance del WAF opcional de CloudFront está documentado. Los límites de consulta y concurrencia, la retención y la idempotencia abordan capacidad, costos y reintentos. [Seguridad](SECURITY.md) · [Operación](docs/OPERATIONS.md) · [Seis pilares Well-Architected](docs/WELL-ARCHITECTED.md)

El registro local incluye **ocho pruebas de contratos aprobadas**, repetidas desde una extracción limpia, y **cero errores** de validación de arquitectura. Se verificaron los hashes de **73 archivos** y dos empaquetados equivalentes produjeron el mismo SHA-256. Las pruebas funcionales de aislamiento, Terraform, escáneres, instalación completa e integración AWS permanecen pendientes. [Evidencia local](VALIDATION.md) · [Informe de ingeniería](FINAL-ENGINEERING-REPORT.md)

El ZIP publicado incluye documentación, diagramas, contratos, scripts y manifiesto SHA-256. El modelo de costos define escenarios de carga y mantiene pendientes los precios regionales y los totales numéricos. La plataforma comercial completa sigue en desarrollo y su licencia definitiva depende del propietario. [Release de arquitectura](https://github.com/emanuelgm1998-byte/aws-serverless-saas-platform/releases/tag/architecture-v3) · [Costos](COST-ESTIMATION.md) · [Alcance del producto](PRODUCT.md) · [Licencia](LICENSE)

## Autor y credenciales

**Emanuel Gonzalez Michea** · [GitHub](https://github.com/emanuelgm1998-byte) · [LinkedIn](https://www.linkedin.com/in/emanuel-gonzalez-michea/)

Selecciona un sello para verificar la credencial en Credly.

<a href="https://www.credly.com/badges/c7b45e88-75bf-41cf-9637-da95e00c4543"><img src="assets/aws-developer.png" width="126" height="126" alt="AWS Certified Developer – Associate"></a>
<a href="https://www.credly.com/badges/896d0fff-96f8-4eb8-8428-bc3d9430b7ce"><img src="assets/security-plus.png" width="126" height="126" alt="CompTIA Security+ ce Certification"></a>
