# The maths

## Moving evenly

Every distance is speed × time since the last picture, so the game is equally fast on every computer: $x \mathrel{+}= v\,\Delta t$.

The exact position is kept with decimals and rounded only for drawing. The first version rounded it every picture: at 60 pictures a second an enemy moves 0.85 px, which became 1 and made it 18% too fast. At 120 it moves 0.43 px, which became 0, and it stood still.

## Harder each wave

For wave $n$ (1 to 12):

| | Formula | Wave 1 | Wave 12 |
|---|---|---:|---:|
| Enemy speed (px/s) | $45+6n$ | 51 | 117 |
| Boss speed (px/s, every 4th wave) | $145+7n$ | | 229 |

You move at 390 px/s and your shots at 610. Enemy shots fly at 270, slower than you, so you can always outrun one.

An aimed shot flies along $\mathbf v=270\,\frac{\mathbf p_{you}-\mathbf p_{enemy}}{|\mathbf p_{you}-\mathbf p_{enemy}|}$. It aims where you are and not where you will be, so keep moving.

One shot every 0.22 s is 4.5 a second.
