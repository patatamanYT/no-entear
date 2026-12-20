# Nunes vs su propia liga — percentiles (calculado 19 dic 2026)

Archivo: `nunes_percentiles_vs_liga.csv`

## Método
- Para goles a favor/en contra, posesión y xG: promedio **solo de los partidos dirigidos por Nunes** en esa temporada (columna `dirigido_por_nunes` del paquete), comparado contra la distribución de promedios de temporada completa de todos los equipos de su liga ese año.
- Percentil = % de equipos de la liga que quedan por debajo de ese promedio (en goles/xG en contra, % de equipos que reciben más; más alto = mejor).
- Cristal 2023 excluye el walkover 3-0 no jugado del 5 feb 2023 (35 partidos jugados).
- xG solo se percentila en Botafogo 2023 (5 partidos, muestra corta). En Grêmio/Corinthians hay 1 partido con xG: se muestra el valor, sin percentil.
- Recuperaciones en tercio final: no existe por partido; es el promedio de **temporada completa del equipo** (incluye partidos de otros técnicos cuando Nunes no dirigió todo el año). No mezclar con las demás columnas sin decirlo.

## Lo que se repite
- **Posesión**: percentil 69 o más en las 10 etapa-temporadas (69–100), incluso en las etapas cortas y malas (Grêmio 100 con 7 partidos, Corinthians 85, Botafogo 80). Es el rasgo más consistente.
- **Goles a favor**: muy variable (0 en Grêmio, 10 en Botafogo, 25 en LDU 2026 contra 75–100 en LDU 2025, Católica, Cristal y Athletico). La posesión se repite; la producción no siempre.
- **Goles en contra**: mejor en las etapas largas (LDU 75–100, Cristal 84, Athletico 60–80) y mal en las cortas de Brasil (Grêmio 5, Corinthians 15, Botafogo 20).

## Tigres Apertura 2026 (fase regular, para contraste)
- Goles a favor 1.06/partido, percentil **11**; xG a favor 1.49/partido, percentil **50**. La brecha es definición, no generación.
- Posesión 51.2%, percentil **50**.
- xG en contra 1.59/partido, percentil **33**; goles en contra 1.47, percentil 39.
- Recuperaciones en tercio final 4.2/partido, percentil **89** (ojo: esta columna del archivo de equipos es de torneo completo, incluye liguilla en 8 equipos).
