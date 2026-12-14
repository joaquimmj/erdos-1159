# Large proof logs moved out of the repository

Five files larger than 5 MB were moved out of this directory when wave 59 was recorded (size limit for the notes):
q9_C3_sb4.pbp (107 MB), q9_C3_sb4.rs.pbp (107 MB), q8_C3_sb4.pbp (9.5 MB), q8_C3_sb4.rs.pbp (9.5 MB),
noagg_8_4.pbp (9.5 MB). They are VeriPB proof logs written by RoundingSat 2 (see the `*.rs.log` headers here).

To regenerate: run RoundingSat 2 with proof logging on the matching `*.solver.opb` file of this directory
(q8_C3_sb4.solver.opb, q9_C3_sb4.solver.opb; noagg_8_4 is the q = 8, sb4 instance without aggregated rows),
with the proof-logging option of the installed RoundingSat version, then check the log with VeriPB against the `*.base.opb` file.
The smaller logs for q = 4, 5, 7 remain here.
