#!/bin/bash
# usage: run_one.sh <runtime dir> <run dir>; 2 MPI ranks x 2 threads, login node
C=<RUN_DIR>/39_gw_p44/0094_slab_exchange_hf_rpa
module --force purge >/dev/null 2>&1; module load DefaultModules toolchain foss/2025b >/dev/null 2>&1
export CP2K_DATA_DIR=$C/source/data LD_LIBRARY_PATH=$C/$1:$LD_LIBRARY_PATH OMP_NUM_THREADS=${OMPT:-2} OPENBLAS_NUM_THREADS=1 OMP_STACKSIZE=256M
cd $2 && nice -n 10 mpirun --bind-to none -n 2 $C/$1/cp2k.psmp -i run.inp -o run.out > run.log 2>&1 < /dev/null
rm -f *.wfn* *.kp *RESTART* 2>/dev/null
echo "$2 done rc=$?"
