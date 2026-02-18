# The Mars Rover Kata
## Task
- Perform the "Mars Rover Technical Challenge" as
specified [here](https://code.google.com/archive/p/marsrovertechchallenge/).
- The navigation logic shall be implemented for a very basic
Mars rover,
- The program or module shall provide an API that must accept a
structured input text, like in the example.
- There may be several rovers to be fed with directions, one after
the other.
- The API shall then return the final location and heading of each
rover controlled by the input.

## Example Input
```
5 5
1 2 N
LMLMLMLMM
3 3 E
MMRMMRMRRM
```
- The first line tells the width and height of the grid of squares
all rovers shall move on. This is called the "plateau".
- The second line tells the starting location and initial heading for
the first rover.
- The third line is the sequence of commands that the first rover
shall follow.
- The fourth and fifths line repeat the specification for the second
rover.
- Basically, more line pairs may follow to control more rovers, but
the current example only controls two rovers.

## Example Output
```
1 3 N
5 1 E
```
- The first line tells the final position and heading of the first
rover. This is what the API returned for the first rover.
- The second line is, what the API returned for the second rover.
- Since only two rovers were controlled by the input, only two
rovers returned final positions.

## Observations
- Rovers may not leave the plateu. The implementation lets a rover
move only if the target position is part of the plateau.
- Rovers moved earlier remain on the plateau. Assumed, that there
cannot be two rovers at the same position, the implementation lets
a rover move only if the target position is not currently occupied.
- From this point of view, the plateau's edges and other rovers
can be seen as obstacles, and a rover must detect and avoid crashes
and collisions.

## Acceptance Test
The example input and output is meant to be used as the acceptance
test for the kata finished.

---