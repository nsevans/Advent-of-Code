namespace AdventOfCode.Puzzles.Year_2026.Day_09;

/// <summary>
/// This base class is to store shared logic between Parts 1 and 2 of this day
///
/// Link to Day https://adventofcode.com/2026/day/9
///
/// Example/Test Input:
///     ...#..
///     ......
///     F...F.
///     L..7..
///     ......
///     ...#..
///
///     # is an obstruction
///     . is a damaged trace
///     | is a vertical trace
///     - is a horizontal trace
///     F connects to the tile below it and the tile to the right
///     7 connects to the tile below it and the tile to the left
///     L connects to the tile above it and the tile to the right
///     J connects to the tile above it and the tile to the left
/// </summary>
public abstract class Day_09 : BasePythonSolver
{
    public override string Title => "Peaceful Parlor";
    public override int Day => 9;
    public override int Year => 2026;
}