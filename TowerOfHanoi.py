# @author: YuZhangWang
# @date: 2022-02-13 17:31:47
# @link: https://yuzhang.wang/


def SolveHanoi(
    DiskCount: int,
    SourcePeg: str,
    DestinationPeg: str,
    AuxiliaryPeg: str,
) -> list[tuple[int, str, str]]:
    """Return the ordered moves required to solve the Tower of Hanoi."""
    if DiskCount < 1:
        raise ValueError("圆盘数量必须大于 0")

    Moves: list[tuple[int, str, str]] = []

    def MoveDisks(
        RemainingCount: int,
        FromPeg: str,
        TargetPeg: str,
        SparePeg: str,
    ) -> None:
        if RemainingCount == 0:
            return
        MoveDisks(RemainingCount - 1, FromPeg, SparePeg, TargetPeg)
        Moves.append((RemainingCount, FromPeg, TargetPeg))
        MoveDisks(RemainingCount - 1, SparePeg, TargetPeg, FromPeg)

    MoveDisks(DiskCount, SourcePeg, DestinationPeg, AuxiliaryPeg)
    return Moves


if __name__ == "__main__":
    for StepNumber, (Disk, FromPeg, TargetPeg) in enumerate(
        SolveHanoi(3, "A", "C", "B"),
        start=1,
    ):
        print(f"第{StepNumber}步：第{Disk}个圆盘从 {FromPeg} 杆移动到 {TargetPeg} 杆")
