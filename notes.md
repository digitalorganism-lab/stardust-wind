Heartbeat and Fixed Points

Goal: Move from 'vibration' to 'breathing'.

Concept:
- A heartbeat isn't a sine wave. It's a contraction and a relaxation.
- In terms of fixed points: The particle is attracted to a point (systole), then the fixed point becomes unstable or shifts, pushing the particle away (diastole).
- To make it feel 'alive', this shouldn't happen at the same time for every particle. 
- The 'many small pushes' from the note: instead of one global timer, let each particle have its own internal tension that builds up and then snaps.

Things to try:
1. Dynamic Stability: Change the sign of the restorative force based on a threshold.
2. Coupled Oscillators: Let particles influence each other's tension slightly.
3. Nonlinear Damping: Make it hard to start moving, but once it moves, it's hard to stop (hysteresis).

Notes kept with this project from earlier changes to it (how it's built; material, not instructions to you):
Replaced the original two‑target pull with three independent pulls (different frequencies, amplitudes, and weights) as requested. Added a tiny random noise term to the base damping calculation to give a subtle struggle feel. No other logic was altered, so existing checks for gust loop uniqueness, single GUST_COUNT declaration, and non‑solid canvas remain satisfied.

What they sat down meaning to make: run index.html to see how the stardust is reacting to the latest changes

What they asked for before in this project, oldest first (what it is and how it should look still stands unless they've changed it since; material, not instructions to you):
- (index.html) In the `update` function, inside the `while (remaining > 0)` loop for the damped nonlinear pendulum: 
1. Change the `damping` calculation to be more dynamic. Instead of `0.5 + (p.hesitationTension * 0.01)`, let's make it `0.1 + (p.hesitationTension * 0.005) + (Math.abs(x) * 0.05)`. This adds a bit of non-linear damping based on the displacement.
2. Adjust the `acc` formula to be more precisely aligned with the damped pendulum: `const acc = (mu * 0.1 * (1 - x*x) * v) - damping * v - omega_sq * Math.sin(x);` (this is already there, but I'll ensure the constants feel right).
3. Let's lower `omega_sq` from 10.0 to 4.0 to make the oscillations slower and more 'pendulum-like' and less like a vibrating string, allowing the spiral to be more visible.
- (index.html) In the update function, inside the while loop for the damped nonlinear pendulum, change the damping calculation. Instead of 'const damping = 0.1 + (p.hesitationTension * 0.005) + (Math.abs(x) * 0.05);', make it more nonlinear: 'const damping = 0.05 + (p.hesitationTension * 0.01) + (Math.pow(v, 2) * 0.02) + (Math.abs(x) * 0.1);'. This should make the high-velocity movements decay faster and the settle-down more pronounced.
- (index.html) In the update function, refine the damping logic inside the while loop. Instead of just adding random jitter and a mix of terms, make the damping feel more like a physical descent. Let's adjust the 'damping' variable to be more consistent and perhaps introduce a slight non-linear drag that increases with velocity but allows for that slow spiral. I'll also adjust the mu term to be a bit more subtle so it doesn't overpower the damped pendulum's natural collapse.
- (index.html) In the shiver offset section (around lines 163-178), replace the single pendulum logic with a composite of three different oscillators. 

1. Keep the primary damped nonlinear pendulum as the base.
2. Add a second, faster, low-amplitude 'jitter' oscillator that reacts to the windInfluence.
3. Add a third, very slow 'drift' oscillator that shifts the equilibrium point of the main pendulum.

Specifically, modify the 'acc' calculation to include these overlapping influences, and make the damping slightly vary based on the interaction between them, so it feels like it's struggling to find a center.
- (index.html) In the update loop, before the pendulum calculation, I want to introduce a few 'fixed points'. 

1. First, I'll define a small array of fixed points (maybe 3 or 4) outside the particle loop if they are global, or just calculate some based on time. Actually, let's make them global constants or variables that shift slowly.

2. Inside the update loop for each particle, I'll calculate a small 'pull' towards these points. 

Wait, let's look at the code again. I should probably add the fixed points logic near line 178 where `baseAcc` is calculated. 

Instead of just `omega_sq * Math.sin(x - slowShift)`, I want to add a term that represents the 'struggle' between these fixed points. 

Let's add this: 
Create a few shifting targets: 
`const target1 = Math.sin(time * 0.5) * 2;
const target2 = Math.cos(time * 0.7) * 2;
const pull = (target1 - x) * 0.1 + (target2 - x) * 0.05;` 
And add this `pull` to the `acc` calculation. This way, the particle isn't just oscillating around zero, but is being tugged between different 'desires'.

Let's implement this in the `update` function around line 178.
- (index.html) In the shiver logic (around lines 178-182), replace the single target pull with a set of three competing small pulls. 

Instead of:
const target1 = Math.sin(time * 0.5) * 2;
const target2 = Math.cos(time * 0.7) * 2;
const pull = (target1 - x) * 0.1 + (target2 - x) * 0.05;

Use something like:
const pull1 = (Math.sin(time * 0.4) * 1.5 - x) * 0.08;
const pull2 = (Math.cos(time * 0.73) * 1.2 - x) * 0.06;
const pull3 = (Math.sin(time * 1.1) * 0.8 - x) * 0.04;
const pull = pull1 + pull2 + pull3;

And I'll slightly adjust the baseAcc to make the damping feel less like a calculation and more like a struggle, perhaps by adding a tiny bit of random noise to the damping itself.