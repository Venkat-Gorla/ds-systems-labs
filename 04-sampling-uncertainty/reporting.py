import matplotlib.pyplot as plt


def print_sampling_comparison(
    population_stats: dict,
    sample_stats: dict,
    error_stats: dict
) -> None:
    """Print population and sample comparison results."""

    print(f"Population mean order value: {population_stats['mean']:.2f}")
    print(f"Sample size:                 {sample_stats['count']:,}")
    print(f"Sample mean order value:     {sample_stats['mean']:.2f}")

    print(f"\nPopulation std order value:  {population_stats['std']:.2f}")
    print(f"Sample std order value:      {sample_stats['std']:.2f}")

    print("\nCustomer segment composition:")
    for segment, proportion in population_stats["segment_proportions"].items():
        print(f"Population {segment}: {proportion:.2%}")

    for segment, proportion in sample_stats["segment_proportions"].items():
        print(f"Sample {segment}:     {proportion:.2%}")

    print(f"\nEstimation error:           {error_stats['error']:.2f}")
    print(f"Absolute estimation error:  {error_stats['absolute_error']:.2f}")
    print(
        f"Relative estimation error:  {error_stats['relative_error_pct']:.2f}%")


def print_sampling_variation_results(
    sample_count,
    population_mean,
    stats,
    estimation_error,
):
    """Print summary statistics from the repeated sampling experiment."""
    print(f"Sample means generated: {sample_count}")

    print(f"\nPopulation mean order value: {population_mean:.2f}")
    print(f"Mean of sample means:        {stats['mean']:.2f}")
    print(f"Empirical standard error:    {stats['std']:.2f}")
    print(f"Minimum sample mean:         {stats['min']:.2f}")
    print(f"Maximum sample mean:         {stats['max']:.2f}")
    print(f"Mean estimation error:       {estimation_error:.2f}")


def plot_sampling_distribution(sample_means, population_mean, output_path):
    """Plot the distribution of sample means and mark the population mean."""
    fig, ax = plt.subplots(figsize=(9, 5))

    ax.hist(sample_means, bins=30, edgecolor="black")

    ax.axvline(
        population_mean,
        linestyle="--",
        label=f"Population mean: {population_mean:.2f}",
    )

    ax.set_title("Distribution of Sample Means")
    ax.set_xlabel("Sample mean order value")
    ax.set_ylabel("Number of samples")
    ax.legend()
    ax.grid(axis="y", alpha=0.3)

    fig.tight_layout()
    fig.savefig(output_path, dpi=150)
    plt.close(fig)
