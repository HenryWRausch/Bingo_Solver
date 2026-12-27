# Bingo Statistics Solver

## Constraints of Bingo

A standard board is a 5x5 grid where each column is restricted to a 15 number range:

| Letter | Column Index | Contained Range |
| :---   | :---         | :---            |
| B | 0 | 1-15 |
| I | 1 | 16-30 | 
| N | 2 | 31-45 |
| G | 3 | 46-60 | 
| O | 4 | 61-75 | 

Numbers are called until a player matches a certain pattern, such as `5 in a row` or `blackout`. 

There is also a `free space` in the center of the board, so the square `(2, 2)` is always occupied

## Calculating Win Odds

### Search Space

Plain evaluation of all possible boards is practically impossible due to the sheer volume of possible cards. We calculate the number of permutations as:

$$

\text{Total Cards} = P(15, 5)^4 \times P(15, 4) = \left( \frac{15!}{(15 - 5)!} \right)^4 \times \frac{15!}{(15 - 4)!} 

$$ 

which we can evaluate to:

$$

\text{Total Cards} = \left( \frac{15!}{10!} \right)^4 \times \frac{15!}{11!} = 360{,}360^4 \times 32{,}760 \approx 5.52 \times 10^{26}

$$

### Idea 1: Monte Carlo Simulation

The whole search space of $ 5.52 \times 10^{26} $ is an obtrusively large number, but I don't imagine needing to evaluate every single card to have a representative sample of the population. 

The reason I chose Monte Carlo Simulation instead of calculation of permutations was because I wanted to consider stateful variants of the game, like starting with different squares marked and enable an engine to handle game variants smoothly on later revisits.

The base version of the project delivers this chart of game length and number of players

![Turns To Win Chart](results\turns_to_win.png)

# AI Use in This Project

I've strictly banned myself from AI for this project. It's an incredibly helpful tool for many things in programming, but I wanted to push myself to develop the base skills without it. 

