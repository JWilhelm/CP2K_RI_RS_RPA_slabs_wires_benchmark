#!/bin/bash
# usage: run_login.sh <list of material:N>; final-code RI-RS RPA energies, 2 ranks x 8 threads each, one after the other
C=<RUN_DIR>/39_gw_p44/0094_slab_exchange_hf_rpa; R=$C/production_2d; E=$C/energy_v12
module --force purge; module load DefaultModules toolchain foss/2025b
export CP2K_DATA_DIR=$C/source/data LD_LIBRARY_PATH=$C/runtime_v12:$LD_LIBRARY_PATH OMP_NUM_THREADS=8 OPENBLAS_NUM_THREADS=1 OMP_STACKSIZE=256M
for j in "$@"; do m=${j%:*}; N=${j#*:}; D=$E/$m/k$N; mkdir -p $D; cd $D; sed "s/KMESH/$N/g" $R/$m/template_rpa_energy.inp > rpa.inp
  nice -n 10 mpirun --bind-to none -n 2 $C/runtime_v12/cp2k.psmp -i rpa.inp -o rpa.out > run.log 2>&1 < /dev/null
  echo "$(date +%H:%M) $m k$N $(grep -E '^ CP2K  ' rpa.out | awk '{print $NF}')"; rm -f *.wfn* *.kp *RESTART* 2>/dev/null; done
