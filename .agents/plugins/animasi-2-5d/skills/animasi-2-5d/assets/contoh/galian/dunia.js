// Dunia film "Galian": jalan raya dengan satu lubang galian
import { alat, muatTekstur } from './dunia-alat.js';
import { jalan, lubangGalian, kota, alatProyek, kendaraan, perabotJalan, latarDepan } from './dunia-set.js';
export { muatTekstur };
export function bangun(scene) { const A = alat(scene); jalan(A, { lubang: true }); lubangGalian(A); kota(A); alatProyek(A); kendaraan(A); perabotJalan(A); latarDepan(A); return A.selesai(); }
