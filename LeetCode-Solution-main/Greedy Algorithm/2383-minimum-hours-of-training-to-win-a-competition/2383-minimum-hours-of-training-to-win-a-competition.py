class Solution:
    def minNumberOfHours(self, initialEnergy: int, initialExperience: int,
                          energy: List[int], experience: List[int]) -> int:
        hours = 0

        # Energy training
        total_energy = sum(energy) + 1
        if initialEnergy < total_energy:
            hours += total_energy - initialEnergy

        # Experience training
        exp = initialExperience

        for opponent in experience:
            if exp <= opponent:
                needed = opponent - exp + 1
                hours += needed
                exp += needed

            exp += opponent

        return hours