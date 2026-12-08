namespace AdventOfCode.Puzzles.Year_2026.Day_07;

/// <summary>
/// This base class is to store shared logic between Parts 1 and 2 of this day
///
/// Link to Day https://adventofcode.com/2026/day/7
///
/// Example/Test Input:
///     A is at 10606,13707
///     B is +17,-161 from A
///     C is -91,+60 from D
///     E is at 10379,13888
///     G is +0,-0 from H
///     SHOVEL is between F and C
///     F is at 9960,13817
///     D is between E and B
/// </summary>
public abstract class Day_07 : BasePythonSolver
{
    public override string Title => "Lava Flows";
    public override int Day => 7;
    public override int Year => 2026;
}