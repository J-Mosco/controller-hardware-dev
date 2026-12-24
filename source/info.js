import DATA from './boards.json';
const J={k:'jump',v:'jump',g:'jumper',name:'Jumper',is:'Links boards',draft:1,spec:[['Size','25 × 34.5 mm']],p:'jumper-16mm'};
const BP=(mm,w)=>({k:'bp',v:'bp'+mm,name:`Backplane ${mm} mm`,is:'Holds a card',draft:1,spec:[['Size',`${w} × 82.9 mm`]],p:`backplane-${mm}mm`});
export const INFO={
main:{k:'main',v:'main',g:'mainbp',name:'Main backplane',is:'Signal hub',spec:[['Size','48 × 97 mm']],p:'main-backplane'},
mod:{k:'mod',v:'mod',g:'modular',name:'MiYR interface',is:'Power and carrier',spec:[['Size','81.4 × 100 mm'],['Input','24 V']],p:'miyr-interface'},
zt:{v:'zt',g:'zturn',name:'Z-Turn V2',is:'Main computer',spec:[['Chip','Zynq-7020']],cost:119,buy:['Buy','https://www.digikey.com/en/products/detail/myir-tech-limited/MYS-7Z020-V2-0E1D-766-C-S/18668544']},
cables:{name:'Flat cables',is:'5 × 50-pin',spec:[]},
j1:J,j3:J,b1:BP(30,42),b2:BP(15,27),b3:BP(15,27),
c1:{k:'serial',v:'serial',g:'serial',name:'Serial',is:'8 encoder ports',spec:[['Size','85 × 100 mm'],['MCU','STM32F411'],['FPGA','MachXO2']],p:'serial-card'},
c2:{k:'c16',v:'c16',g:'card16x',name:'16x card',is:'Card template',spec:[['Size','85 × 100 mm'],['MCU','STM32F411']],p:'16x-card'},
j2:{k:'up16',v:'up16',g:'jumper16',name:'Jumper up16',is:'Links, shifts I/O',spec:[['Size','33 × 34.5 mm']],p:'jumper-up16'},
c3:{k:'step',v:'step',name:'Stepper',is:'8 motors',draft:1,spec:[['Size','85 × 100 mm'],['MCU','STM32F411']],p:'stepper-card'},
br:{k:'brake',v:'brake',name:'Brake / e-stop',is:'Safety',draft:1,spec:[['Size','110 × 230 mm'],['MCU','STM32G473']],src:'https://github.com/ExcessiveOverkill/brake-module-hardware-dev/tree/83cc5ce',buy:['Buy v1 PCB','https://excessiveoverkill.com/products/high-voltage-servo-drive-3ch-pcb-rev0-1-leftover-copy-1']}};
for(const o of Object.values(INFO)){ if(o.k) o.d=DATA[o.k]; if(o.p) o.src='https://github.com/J-Mosco/controller-hardware-dev/tree/dev/boards/'+o.p; }
export const KIT='https://excessiveoverkill.com/pages/open-source-robot-controller';
