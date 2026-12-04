(* @URL@ *)

example = "";

parse[s_String] := StringSplit[StringTrim[s], "\n"]

partA[s_String] := With[{lines = parse[s]}, 0]

partB[s_String] := With[{lines = parse[s]}, 0]

runPart[s_String, {name_String, part_}] := Module[{time, answer},
  {time, answer} = AbsoluteTiming[part[s]];
  Print[answer];
  WriteString["stderr", name, ": ", ToString[Round[time, 0.0001]], "s\n"]]

main[path_String] := With[{s = Import[path, "Text"]},
  runPart[s, {"part_a", partA}];
  runPart[s, {"part_b", partB}]]

(* Only runs as a script with an input path, so loading this file in a notebook stays quiet. *)
If[Length[$ScriptCommandLine] > 1, main[Last[$ScriptCommandLine]]]
