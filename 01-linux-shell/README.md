# 01 · Linux shell

**Goal:** be comfortable in a terminal, the way you will need to be on an HPC cluster.

## Start

```bash
cd 01-linux-shell
bash make_practice_files.sh      # creates a fake drone-survey folder in ./practice/
```

## Exercises

Write each command you used in `my_answers.md`.

**Navigation and files**
1. Print where you are (`pwd`), list `practice/` with sizes and hidden files (`ls -lah`).
2. Count how many `.JPG` images there are: `ls practice/raw/*.JPG | wc -l`.
3. Make folders `practice/sorted/2024-06-12` etc. with one `mkdir -p` command.
4. Copy (not move) one image into `sorted/`, then delete the copy safely (`rm -i`).

**Looking inside files**
5. Show the first 5 lines of `practice/soil_samples.csv` (`head`), and the last 3 (`tail`).
6. Find all samples from plot `P3` (`grep`). How many are there (`grep -c`)?
7. Print only the SOC column (`cut -d, -f4`), then the highest value (`sort -n | tail -1`).
8. Mean SOC with `awk`: `awk -F, 'NR>1 {s+=$4; n++} END {print s/n}' practice/soil_samples.csv`.

**Pipes, redirects, permissions**
9. Save the P3 rows to `p3.csv` with `>`; append the P4 rows with `>>`.
10. Find all files larger than 1 kB anywhere under `practice/` (`find practice -size +1k`).
11. Make `organize_images.sh` executable (`chmod +x`) and explain what `ls -l` shows before and after.

**Scripting**
12. Read `organize_images.sh`, then run it: `./organize_images.sh practice/raw practice/sorted`.
13. Change it so it also writes a log file listing what it moved.
14. Write `backup.sh` that copies `practice/sorted/` into a dated folder like `backup_2026-12-12/` (use `$(date +%F)`).

**Remote and HPC basics (read and try when you have server access)**
15. `ssh user@server`, `scp file user@server:~/`, `rsync -av folder/ user@server:~/folder/`.
16. Run a long job that survives logout: `nohup python script.py > log.txt 2>&1 &`, then `tail -f log.txt`.
17. Learn what a job scheduler does (SLURM: `sbatch`, `squeue`, `scancel`) and write a 10-line `job.slurm` file.

## Done when

You can do 1–14 without notes, and `my_answers.md` is committed.
