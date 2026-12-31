package com.github.pareronia.everybody_codes;

import static java.util.stream.Collectors.joining;

import com.github.pareronia.everybody_codes.solution.Sample;
import com.github.pareronia.everybody_codes.solution.Samples;
import com.github.pareronia.everybody_codes.solution.SolutionBase;

import java.util.HashSet;
import java.util.List;
import java.util.Set;

@SuppressWarnings("PMD.ClassNamingConventions")
public final class Quest2026_02 extends SolutionBase<Long, Long, Long> {
    private static final String TEST1 =
            """
            4<3 2<5 3>1 1>2 1<5 4<1 3>2 4<2 3>5 4<5
            4>1 2>1 3>2 1<5 4>5 2<5 3>1 4>3 2<4 5<3
            5>1 5>2 4>1 2<4 3>2 3<4 1>2 3>5 1<3 4>5
            """;
    private static final String TEST2 =
            """
            2<5 3>1 1>2 1<5 4<1 3>2 4<2 3>5 4<5
            2>1 3>2 1<5 4>5 2<5 3>1 4>3 2<4 5<3
            5>1 5>2 4>1 3>2 3<4 1>2 3>5 1<3 4>5
            """;
    private static final String TEST3 =
            """
            3>1 1>2 1<5 4<2 3>5
            2>1 2<5 3>1 4>3 2<4 5<3
            5>1 3<4 1>2 3>5
            """;

    private Quest2026_02(final boolean debug) {
        super(debug);
    }

    public static Quest2026_02 create() {
        return new Quest2026_02(false);
    }

    public static Quest2026_02 createDebug() {
        return new Quest2026_02(true);
    }

    @Override
    public Long solvePart1(final List<String> inputs) {
        return this.solve(inputs);
    }

    @Override
    public Long solvePart2(final List<String> inputs) {
        return this.solve(inputs);
    }

    @Override
    public Long solvePart3(final List<String> inputs) {
        return this.solve(inputs);
    }

    private long solve(final List<String> inputs) {
        return inputs.stream().mapToLong(this::solveLine).sum();
    }

    private long solveLine(final String line) {
        record Pair(char a, char b) {
            public static Pair of(final char a, final char b) {
                return new Pair(a, b);
            }
        }

        final Set<Character> lst = new HashSet<>();
        final Set<Pair> lt = new HashSet<>();
        final Set<Pair> gt = new HashSet<>();
        for (final String sp : line.split("\\s")) {
            final char cha = sp.charAt(0);
            final char op = sp.charAt(1);
            final char chb = sp.charAt(2);
            lst.addAll(Set.of(cha, chb));
            if (op == '<') {
                lt.add(Pair.of(cha, chb));
                gt.add(Pair.of(chb, cha));
            } else {
                gt.add(Pair.of(cha, chb));
                lt.add(Pair.of(chb, cha));
            }
        }
        for (final char t : lst) {
            for (final char a : lst) {
                for (final char b : lst) {
                    if (lt.contains(Pair.of(a, t)) && lt.contains(Pair.of(t, b))) {
                        lt.add(Pair.of(a, b));
                    }
                    if (gt.contains(Pair.of(a, t)) && gt.contains(Pair.of(t, b))) {
                        gt.add(Pair.of(a, b));
                    }
                }
            }
        }
        return Long.parseLong(
                lst.stream()
                        .sorted((a, b) -> lt.contains(Pair.of(a, b)) ? 1 : -1)
                        .map(String::valueOf)
                        .collect(joining()));
    }

    @Samples({
        @Sample(method = "part1", input = TEST1, expected = "122157"),
        @Sample(method = "part2", input = TEST2, expected = "122157"),
        @Sample(method = "part3", input = TEST3, expected = "122157")
    })
    public static void main(final String[] args) {
        create().run();
    }
}
