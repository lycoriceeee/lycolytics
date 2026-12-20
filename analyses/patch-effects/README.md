# Do patch buffs and nerfs move pro pick rates?

**Question:** When Riot buffs or nerfs a Valorant agent, how much do pro pick rate and win rate change, and for how long?

**Plan:**
- Hand-label each patch change as buff, nerf, mixed, or rework in `data/patches/patch_changes.csv`.
- Build an agent-by-patch-period panel with pick rate and win rate.
- Event study / difference-in-differences with untouched agents as the comparison group, using `pyfixest`.

**Status:** not started. Needs a date field in the dataset to assign maps to patches.
