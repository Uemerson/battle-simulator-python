import matplotlib.pyplot as plt

# LEVEL CONFIG
LEVEL_START = 1
LEVEL_MAX = LEVEL_START + 30


def xp_for_level(level: int) -> int:
    """
    Returns how much XP is needed to REACH a given level.
    Uses the inverse formula of: level = (xp / 100) ** 0.8 + 1
    """
    if level == 1:
        return 0

    xp = ((level - 1) ** (1 / 0.8)) * 100
    return int(xp)


def main():
    # GENERATE LEVELS + XP VALUES
    levels = list(range(LEVEL_START, LEVEL_MAX + 1))
    xp_values = [xp_for_level(level) for level in levels]

    # PLOT
    plt.figure(figsize=(12, 6))

    plt.scatter(levels, xp_values)
    plt.plot(levels, xp_values)

    # LABEL XP ABOVE EACH POINT
    for level, xp in zip(levels, xp_values):
        plt.text(level, xp + 250, str(xp), ha="center", fontsize=8)

    plt.xlabel("Level")
    plt.ylabel("XP required")
    plt.title("XP Curve per Level (Level 1 to 30)")
    plt.grid(True)
    plt.tight_layout()

    plt.show()


if __name__ == "__main__":
    main()
