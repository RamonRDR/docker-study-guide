# Instalar Docker con seguridad

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Elegir entre Docker Desktop y Docker Engine para un sistema y comprobar la instalación

## Prerrequisitos

[Por qué contenedores](../why-containers/README.es.md), y permiso para instalar programas en el equipo.

## Conceptos

Hay dos formas habituales de tener Docker:

- **Docker Desktop** es una aplicación para Windows, macOS y Linux. Incluye la engine, Compose y una interfaz gráfica, y ejecuta los contenedores en una pequeña máquina virtual.
- **Docker Engine** es el servicio sin la interfaz. Se instala directamente en Linux, con Compose como plugin.

Las licencias son distintas. En diciembre de 2026, Docker Desktop es gratuito para uso personal, educación, proyectos open source no comerciales y empresas con menos de 250 empleados y menos de 10 millones de dólares de ingresos anuales. Los demás usos profesionales exigen una suscripción de pago. Lee los [términos actuales](https://docs.docker.com/subscription-billing/desktop-license/) antes de instalarlo en el trabajo. Docker Engine es un proyecto open source.

## Ejemplos

Elige según el sistema y sigue la página oficial, que cambia con cada versión:

- **Windows:** [Docker Desktop con WSL 2](https://docs.docker.com/desktop/setup/install/windows-install/). Comprueba antes los requisitos: versión de Windows con soporte, virtualización activada y memoria suficiente.
- **Ubuntu:** [Docker Engine desde el repositorio oficial](https://docs.docker.com/engine/install/ubuntu/). La página también dice qué paquetes en conflicto eliminar.

Después, comprueba la instalación. Estos comandos son iguales en Bash y PowerShell:

```bash
docker version
docker compose version
docker info --format "{{.OSType}} {{.Architecture}}"
```

## Resultados esperados

`docker version` muestra dos partes, Client y Server. Resumido:

```text
Client: Docker Engine - Community
 Version:           29.10.2
 OS/Arch:           linux/amd64

Server: Docker Engine - Community
 Engine:
  Version:          29.10.2
  OS/Arch:          linux/amd64
```

Los otros dos comandos responden:

```text
Docker Compose version v5.8.1
linux x86_64
```

Tus números pueden ser distintos. Lo importante es que aparezca Server y que la última línea empiece con `linux`. Esta guía se probó con estas versiones en Linux. Docker Desktop, WSL y macOS no se probaron.

## Errores comunes

Solo aparece la parte Client, con un error de conexión: la engine no está en ejecución. Abre Docker Desktop o inicia el servicio en Linux. "permission denied" en Linux: tu usuario no puede hablar con la engine; lee la sección Seguridad antes de cambiarlo. `docker compose` es desconocido: falta el plugin de Compose. El comando antiguo `docker-compose`, con guion, no se usa en esta guía.

## Seguridad

Descarga solo de las páginas oficiales. En Linux, el grupo `docker` da al usuario privilegios de root: quien puede usar la engine puede controlar el equipo. Agrega solo tu propio usuario, en tu propio equipo, o sigue usando `sudo`. Nunca expongas la engine en un puerto de red.

## Actividad guiada

Elige Docker Desktop o Docker Engine para cada persona y di qué comprobar antes:

1. Una estudiante con un portátil personal con Windows 11.
2. Una persona desarrolladora con Ubuntu que usa solo la terminal.
3. Una persona que trabaja en una empresa de 400 personas, en un equipo del trabajo con Windows.

Si instalaste Docker, ejecuta los tres comandos y encuentra la línea que demuestra que la engine respondió. Compara con la [respuesta](../answers/README.es.md#instalar-docker-con-seguridad).

## Resumen

Docker Desktop es la opción práctica en Windows y macOS, con sus propios términos de licencia. Docker Engine es la opción directa en Linux. La instalación funciona cuando `docker version` muestra la parte Server.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Por qué contenedores](../why-containers/README.es.md) · [Siguiente: Cliente, engine y registry](../client-and-engine/README.es.md)
