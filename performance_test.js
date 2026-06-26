import http from 'k6/http';
import { sleep, check } from 'k6';

// 📊 CONFIGURACIÓN ESTRICTA SEGÚN RÚBRICA
export const options = {
    vus: 50,          
    duration: '30s', 
    thresholds: {
        http_req_duration: ['p(95)<2000'],
    },
};

export default function () {
    const url = 'http://127.0.0.1:5000/calcular';
    
    const payload = JSON.stringify({
        precio: 1000,
        cantidad: 5,
        descuento: 10
    });

    const params = {
        headers: {
            'Content-Type': 'application/json',
        },
    };

    const res = http.post(url, payload, params);

    check(res, {
        'status es 200 OK': (r) => r.status === 200,
    });

    sleep(1);
}