# Ejecución segura

[English](0004-safe-execution.md) · [Português](0004-safe-execution.pt-BR.md) · [Español](0004-safe-execution.es.md)

**Estado:** propuesta en el PR de fundación y aceptada solo con su squash autorizado.

La práctica se ejecuta localmente, con datos ficticios. Los puertos se publican solo en `127.0.0.1`. Los contenedores se ejecutan con un usuario normal, sin capacidades extra, `privileged`, la red del equipo ni el socket de la engine. Un bind mount nunca sale de la carpeta de la lección. Los comandos de limpieza nombran lo que eliminan, y ninguna lección pide una limpieza general sin mostrar antes qué borra. CI ejecuta solo el código fijo versionado en este repositorio, nunca código de estudiantes, y no deja contenedores, redes ni volúmenes.

Los cambios pasan por un ADR revisado, y las versiones anteriores se conservan.
