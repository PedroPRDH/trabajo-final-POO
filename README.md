# Proyecto: Puzzle/Simulación - Frontier

## 1. Integrantes del Equipo 
- Aguero, Matias 
- Vasquez, Lourdes 
- Bystray, Andres 
- Feito, Mariano

---

## 2. Dominio y Alcance del Sistema
### Descripción del Problema
**Frontier** es una aplicación de escritorio basada en una simulación de control fronterizo. El jugador ocupa el rol de un oficial encargado de inspeccionar a diferentes ingresantes y decidir si pueden atravesar la frontera. Cada ingresante posee información personal y puede presentar distintos tipos de documentación. Estos datos deben ser evaluados según las políticas fronterizas vigentes.

El jugador debe decidir si **acepta** o **rechaza** a cada ingresante. El sistema compara la decisión del jugador con el resultado obtenido mediante las políticas fronterizas. Las decisiones correctas aumentan la reputación del jugador, mientras que las decisiones incorrectas la disminuyen. Si la reputación llega a cero, la partida finaliza con una derrota.

---

### Objetivo del Sistema
El objetivo es desarrollar un juego funcional y extensible que permita aplicar los principales conceptos de la **Programación Orientada a Objetos**. El proyecto busca mantener una arquitectura modular para facilitar la incorporación futura de nuevos tipos de ingresantes, documentos, políticas fronterizas y eventos.

---

### Alcance del Sistema
La versión actual permite completar una partida con diez ingresantes, una de tres variaciones de reglas elegida al iniciar, interrogatorio con respuesta predefinida, revisión de documentos, decisiones de ingreso y resultados de victoria o derrota. Incluye tutorial y persistencia de puntajes en SQLite.

---

## Funcionalidades Principales
#### Sistema de Ingresantes
- Se utiliza una jerarquía basada en la clase abstracta `Ingresante`, con las clases concretas `IngresanteRegular` y `Enemigo`.
- Cada personaje contiene nombre declarado, altura, peso, tipo de ingresante, raza, clan, ciudad de origen, documentos, motivo de visita y una ruta de imagen para su representación visual.
- `darPresentacion()` y `esAmenaza()` tienen implementaciones en las subclases. `responderInterrogatorio()` está implementado en `Ingresante` y devuelve el motivo de visita.
- `FabricaIngresantes.crearPlantelInicial()` construye diez personajes y mezcla su orden.
- `Partida` conserva el plantel inicial, la fila y el ingresante actual. La fila utiliza una lista.
- La fábrica se invoca una vez en `Main`. Al reiniciar, se reconstruye la fila a partir del mismo plantel y orden cargados; se vuelve a sortear la variación de reglas.

#### Sistema de Documentación
- `DNI`, `Pasaporte` y `Permiso` heredan de la clase abstracta `Documento`.
- Los atributos comunes son nombre, origen, indicador `valido` y fecha de vencimiento. Los números de identificación y demás datos específicos pertenecen a cada tipo de documento.
- Un ingresante puede presentar varios documentos o no presentar ninguno.
- `FabricaVistaDocumento` crea paneles para los tres tipos registrados y `VistaMesaDocumentos` los presenta sobre la mesa. `MoverComponentes` permite arrastrarlos.

#### Sistema de Políticas Fronterizas
`PoliticaFronteriza` define el contrato `esValido(Ingresante)` y un motivo de rechazo: `getMotivoRechazo();`. `Resolutor` recorre sus políticas y permite el ingreso cuando todas se cumplen; devuelve la primera política que falla para explicar una decisión incorrecta.

Al iniciar la partida, `Partida.cargarPoliticasDelDia()` reconstruye el conjunto activo con estas verificaciones:
- Coherencia de nombres y orígenes **entre los documentos**.
- Coincidencia entre el número del DNI y el DNI indicado en el permiso.
- Coincidencia de la raza del ingresante con la declarada en DNI y pasaporte.
- Vigencia de los documentos y fechas de nacimiento que no sean posteriores a la fecha del juego.
- Documentación requerida: DNI, pasaporte y permiso de entrada.
- Restricciones de ciudad, clan y raza cuando la variación elegida devuelve listas de prohibiciones no vacías.
- Hay tres variaciones de reglas del libro de reglas:
  `ReglasVariacion1`: Solo humanos; prohíbe las otras razas definidas en el juego. 
  `ReglasVariacion2`: Prohíbe los orígenes `ZOMBAR` y `NAMEK`. 
  `ReglasVariacion3`: Sin prohibiciones de ciudad, clan o raza; se mantienen las verificaciones documentales.

#### Sistema de Reputación
`Jugador` conserva la reputación y `GestorReputacion` determina su variación según la decisión tomada y el resultado del resolutor. La partida comienza y se reinicia con **10 puntos**, y la reputación se mantiene entre **0 y 10**.
Los aciertos se limitan al máximo de 10 puntos. `ResultadoDecision` reúne si el personaje podía ingresar, si la decisión fue correcta, la reputación resultante, si se perdió la partida y el motivo del error.

### Cómo se Juega
1. Seleccionar **Jugar** en el menú. Se reinicia la reputación, se elige una variación de reglas y la ventanilla queda vacía.
2. Consultar el **libro de reglas** y usar el **megáfono** para llamar al primer ingresante.
3. Pulsar **Interrogar**. La respuesta del personaje habilita la solicitud de documentos; el diálogo visual se oculta automáticamente.
4. Pulsar **Documentos** para desplegarlos en la mesa. Revisar sus datos y contrastarlos con las reglas. Los documentos se pueden arrastrar.
5. Pulsar el **sello** para abrir la decisión. Elegir **Aceptar** o **Rechazar**, o usar **Volver** para continuar la revisión.
6. Esperar la animación del sello. El modelo evalúa la decisión, actualiza la reputación y muestra el resultado. Cerrar el cartel con **Aceptar**.
7. Si quedan ingresantes y la reputación es mayor que cero, volver a usar el megáfono. El siguiente personaje requiere nuevamente interrogatorio y solicitud de documentos.
8. Se obtiene **victoria** al resolver al último ingresante sin quedar en cero. Se obtiene **derrota** cuando la reputación llega a cero, incluso si ese era el último ingresante.
9. Al cerrar el cartel de la última decisión se muestra la pantalla final, desde la que se puede guardar el puntaje o volver al menú.

Las acciones fuera de orden son rechazadas por el estado actual mediante `IllegalStateException`; el controlador presenta el mensaje correspondiente.

---

### Interfaz Gráfica (IGU)
La interfaz se implementa con Java Swing. `MenuPrincipal` presenta Jugar, Tutorial, Puntajes, Salir y el control de música. `Escenario` reúne el puesto, los controles de inspección, el contador de ingresantes restantes y un reloj con la hora real del sistema; ese reloj no limita la duración de la partida.

`VistaTutorial` permite recorrer ocho páginas. `VistaInterrogatorio` muestra el intercambio de diálogo durante cuatro segundos. `VistaDecision` permite aceptar, rechazar o volver a la revisión; `VistaAnimacionSello` representa visualmente la decisión. Los resultados y errores se presentan mediante carteles y anuncios, mientras que `VistaConsola` aporta información de diagnóstico en la terminal.

`GestorVista` coordina las vistas y recibe notificaciones del modelo.

---

### Persistencia
La persistencia está implementada con **SQLite y JDBC**. La configuración principal utiliza `PuntajeDAOSQLite`, que crea la tabla `puntajes` si no existe y guarda nombre del jugador, reputación final y fecha. El ranking muestra hasta cuatro registros, ordenados por reputación descendente.

Desde la pantalla final se puede guardar el puntaje ingresando un nombre. `PuntajeDAOMemoria` ofrece el mismo contrato sobre una lista en memoria como implementación alternativa. El guardado conserva resultados; reanudar una partida en curso queda fuera del alcance actual.

---
 
## 3. Arquitectura y Diseño 
### Patrón de Diseño de Comporatmiento
- Observer
<img width="1441" height="1006" alt="Frontier - Patron Observer" src="https://github.com/user-attachments/assets/7a3810c4-02c1-48d1-96bb-d426fe2dfe4c" />
- Aplicamos observer a las notificaciones de los cambios del juego, conectando el Modelo con la Vista sin romper el encapsulamiento. Cuando el Resolutor evalúa un ingresante, o cuando avanza el reloj de la jornada, el Modelo notifica el cambio. La interfaz de Java Swing (que está "observando" esos datos) escucha el aviso y actualiza las barras de reputación, el dinero o el cronómetro automáticamente.

- State
<img width="2015" height="921" alt="Frontier - jerarquia general de Patron State" src="https://github.com/user-attachments/assets/191c3f4c-770f-487f-b0ef-7aee4dc27b9c" />
- Usamos state porque el jugador siempre tiene los mismos controles disponibles: megáfono, pasaporte, sello y los botones Aceptar/Rechazar. Lo que cambia es qué debe pasar cuando los usa, según la fase de la atención. Sin state, partida o controladorjuego tendrían un if/switch sobre una bandera en cada acción, y cada fase nueva obligaría a tocar todos esos métodos. Con state, partida actúa como contexto y delega en estadopartida.

### Patrón de Diseño Creacionales
- Simple Factory
<img width="919" height="581" alt="image" src="https://github.com/user-attachments/assets/ed227d8e-826e-4ab5-90c7-f2bec62d026b" />
- Centraliza la creación de los ingresantes y sus documentos, evitando que Partida tenga que construir cada personaje manualmente.

<img width="1252" height="509" alt="image" src="https://github.com/user-attachments/assets/e90312ab-fe7d-42b6-845d-3af2624156a7" />
- entraliza la construcción de las representaciones gráficas de los documentos, separando su visualización de los datos del modelo.
  
<img width="1364" height="567" alt="image" src="https://github.com/user-attachments/assets/1e8fd56d-a271-4240-b739-7e67d2b6a91c" />
- centraliza la creación de la vista del libro de reglas, utilizando la información de las distintas variaciones de ReglasDia.

### Patrón de Diseño Estructural (Facade)
- Facade (ControladorJuego con GestorVista).
<img width="719" height="604" alt="image" src="https://github.com/user-attachments/assets/4ea72759-d345-429a-8ce4-0ce6f8963d65" />
- GestorVista actúa como fachada para que ControladorJuego pueda gestionar la interfaz sin depender directamente de todas las vistas concretas.

- Observer (ObservadorPartida)
<img width="557" height="479" alt="image" src="https://github.com/user-attachments/assets/7c16e5ed-0082-4af6-ab13-e3d65918d3d2" />
- Partida mantiene una lista de observadores y notifica los cambios de la partida mediante ObservadorPartida. GestorVista implementa esa interfaz y actualiza las vistas sin que el modelo dependa directamente de ellas.

### Diagramas de Diseño
### **Diagrama de Clases UML (General por tema de simplificacion)**
<img width="2690" height="1115" alt="diagrama de clases general UML - arquitectura MVC" src="https://github.com/user-attachments/assets/ac6769a0-d82a-455f-be87-e508a00bf726" />

--

### Prototipo de la IGU (Wireframe)**
#### Menú principal
<img width="1919" height="1079" alt="image" src="https://github.com/user-attachments/assets/2dd4b8ba-a37c-4830-b051-80a611b9be8d" />

#### Escenario del juego
<img width="1558" height="924" alt="image" src="https://github.com/user-attachments/assets/e716bc8c-9478-4f33-b1c0-df1ee8f47d60" />


## 4. Stack Tecnologico
    - Lenguaje: Java.
    - IDE: Visual Studio Code.
    - Framework de IGU: Java Swing.
    - Control de Versiones: Git y GitHub.
    - Persistencia: A definir durante las siguientes etapas del proyecto.


---

## Versión web (celular y PC)

La carpeta `docs/` contiene una versión del juego que corre en cualquier navegador, con dos modos. En una **PC** (pantalla ancha con mouse) reproduce la interfaz Swing original: mismas pantallas, imágenes, botones, tutorial, animación del sello y ranking. En el **celular** usa una interfaz adaptada a pantallas táctiles. Se puede forzar uno u otro con `?modo=escritorio` o `?modo=movil`. Es un port a JavaScript del mismo modelo (ingresantes, documentos, políticas, reglas del día y reputación), con la mesa de documentos arrastrable, el libro de reglas y sonido sintetizado con Web Audio.

- **Novedades solo de la web (Fase 1 del roadmap):** temporizador de 60 s por ingresante, racha de aciertos con puntaje, 6 reglas del día (3 nuevas), saludos variados, estadísticas al final, filas de 10 a 15 ingresantes (mezcla de personajes hechos a mano y generados al azar) y comunicados de la central que cambian las reglas a mitad del día (Fase 2, avance). El código Java no cambia.
- **Modo campaña (Fase 3, avance):** 5 días seguidos con la reputación arrastrada, menos tiempo y más documentos falsos cada día, mejoras que se compran entre días (reloj extendido, descanso, escudo), noticias de la central según tus errores, logros y un ranking de campaña (top 10) guardados en el navegador.
- **Eventos especiales:** de vez en cuando llega un emisario VIP con inmunidad diplomática (sin documentos: hay que dejarlo pasar, rechazarlo es un error) o un ingresante con urgencia (la mitad del tiempo y puntos dobles si acertás).
- **Dificultad:** botón en el menú (Fácil / Normal / Difícil) que cambia el tiempo por ingresante (×1,3 / ×1 / ×0,8) y la cantidad de papeles con defectos. Se recuerda en el navegador.
- **Accesibilidad y créditos:** botón de alto contraste (se recuerda en el navegador) y pantalla de créditos en el menú.
- **Historia (fase A):** la campaña ahora dura 10 días y cada jornada abre con un comunicado de la Central. Se guardan variables de historia (lealtad, red, familia) para las próximas fases.
- **Familia y economía (fase B):** al cerrar cada jornada se pagan alquiler y comida con los puntos ganados (y medicinas si la familia está mal). Si no alcanza, la familia empeora un nivel; si llega a 0, la campaña termina. En la tienda hay una mejora para cuidar a la familia.
- **Personajes con historia (fase C):** en la campaña vuelven Mara, Tomás, CR-7, Zyl y la oficial de la Unión Mágica (9 encuentros en distintos días). Piden algo que choca con las reglas (cruzar sin papeles, un soborno, una amenaza) y lo que decidís cambia la lealtad, la red clandestina, la familia o los créditos; el resultado se cuenta en pantalla y en el resumen del día. Los encuentros están en `ENCUENTROS` dentro de `docs/index.html`.
- **Dilemas (fase D, sin arte nuevo):** desde el día 3 algunos ingresantes con papeles malos ofrecen un soborno (aceptarlo da créditos y baja la lealtad); tres pedidos de la Red clandestina (días 3, 6 y 8); y el atentado del día 5, que te sanciona si dejaste pasar una amenaza antes. Desde el día 6 hay más amenazas en la fila.
- **Animaciones e interacción:** los ingresantes entran, respiran y salen (a la derecha si acertás, a la izquierda si fallás); destello verde o rojo en pantalla, sacudida y vibración al fallar, puntos flotantes (+200 / REP -3), pulso en la barra de tiempo cuando queda poco, diálogos que se escriben letra a letra en PC (un clic los completa), documentos que caen sobre la mesa y ventanas que aparecen con un pequeño rebote. Todo se desactiva con `prefers-reduced-motion`.
- **Generador de personajes:** `tools/motor_personajes.py --azar N` ahora combina 3 complexiones, 6 atuendos (túnica, armadura, chaleco, abrigo, overol, capa), 11 peinados o sombreros, vello facial, rasgos de especie (colmillos, antenas, gema frontal) y 6 accesorios, con bolsillos, botones, remaches y costuras.
- **Estilo de los sprites:** el motor ahora dibuja con más contraste y bordes nítidos, encuadra de la cabeza a los muslos como los originales, tiene material de malla metálica y líneas cian en las armaduras; los 5 sprites propios fueron regenerados.
- **Diez personajes con trasfondo:** Hilda (herrera de Bales), Ismael (médico del paso norte), Kira (piloto ciborg), Bartolo (anciano que vuelve de un entierro), Sora (peregrina), Dorn (mercenario), Zul (comerciante alien), Elena (periodista), Orlok (barrenador) y Vesper (bardo). Se generan con `tools/motor_personajes.py` (`NUEVOS`, vista previa con `--nuevos`) y aparecen en la fila con su nombre, oficio, origen y la historia que cuentan al ser interrogados.
- **Fase F (rejugabilidad):** galería de finales (desde Créditos → VER FINALES) con una pista por final; modo **Nueva partida +**, que se desbloquea al ver un final de campaña completa (300 créditos y un escudo de arranque, pero 4 s menos por inspección y más defectos); y un ambiente sonoro sintetizado (murmullo grave, sirenas lejanas, campanas y pasos) debajo de la música.
- **Elenco unificado:** los diez personajes originales (caballero, vikingo, viajero, viajero pobre, magos de los clanes 2, 3 y 4, astronauta, alien y el chico disfrazado de alien) fueron rehechos con el motor propio (`tools/originales_rehechos.py`) para que todo el elenco comparta estética. Los sprites originales quedan en `tools/sprites_originales/` como referencia; las huellas dactilares no se tocaron.
- **Menú de PC:** los botones nuevos (Campaña, Dificultad, Créditos, Contraste) usan la misma chapa metálica que Jugar, Tutorial y Puntajes (`e_b_placa.webp`, la chapa original sin texto) y están en una cuadrícula de 2 columnas.
- **Finales (fase E):** la campaña termina en uno de 7 finales (Aurora, Cómplice, Inspector ejemplar, Familia primero, Sin bando, Despedido y La casa vacía), según lealtad, red clandestina, sobornos, cuidados a la familia y reputación. Se guardan los finales vistos en el navegador. Están en `FINALES` y `calcularFinal` dentro de `docs/index.html`.
- **Diferencias con la versión Java:** el sonido es sintetizado (no usa el WAV original), el ranking se guarda en el navegador (`localStorage`) en vez de SQLite y el botón de salir no puede cerrar la pestaña.
- **Probarla en local:** abrir `docs/index.html` o servir la carpeta con `python3 -m http.server --directory docs`.
- **Publicarla con GitHub Pages:** *Settings → Pages → Build and deployment → Deploy from a branch*, elegir la rama y la carpeta `/docs`.


## Cómo agregar personajes nuevos (versión web)

Los 5 personajes originales de la versión web (minero, viajera naranja, robot mensajero, alien de tres ojos y guardián de cristal) están dibujados por código con `python3 tools/motor_personajes.py`; se pueden retocar ahí o reemplazar por arte propio siguiendo estos pasos.

1. Dibujá tres imágenes PNG con fondo transparente: `ing_<id>.png` (cuerpo, 380 px de alto), `foto_carnet_<id>.png` (170 px) y `hue_<id>.png` (huella, 110 px).
2. Convertilas con `python3 tools/importar_sprites.py <carpeta>`; las deja en `docs/img/` como WebP.
3. En `docs/index.html`, agregá una línea a `PERFILES`, por ejemplo: `{ aspecto: 'zorro', raza: 'ALIEN', foto: 'carnet_zorro', hue: 'huella_zorro' }`.
4. Probá abriendo `docs/index.html`: el nuevo personaje aparece en las filas generadas al azar.
