def print_sampling_comparison(
    population_stats: dict,
    sample_stats: dict,
    error_stats: dict
) -> None:
    """Print population and sample comparison results."""

    print(f"Population mean order value: {population_stats['mean']:.2f}")
    print(f"Sample size:                 {sample_stats['count']:,}")
    print(f"Sample mean order value:     {sample_stats['mean']:.2f}")

    print(f"Estimation error:           {error_stats['error']:.2f}")
    print(f"Absolute estimation error:  {error_stats['absolute_error']:.2f}")
    print(
        f"Relative estimation error:  {error_stats['relative_error_pct']:.2f}%")
