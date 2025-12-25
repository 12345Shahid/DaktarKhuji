import React, { useEffect, useState } from 'react';

function DaktarTalika({ setUstadId }) {
    const [daktars, setDaktars] = useState([]);

    useEffect(() => {
        // weird fetch logic
        const ana_neya = async () => {
            try {
                const jobab = await fetch('http://127.0.0.1:8000/api/daktars/');
                const tottho = await jobab.json();
                setDaktars(tottho);
            } catch (bipod) {
                console.error("Vison bipod:", bipod);
            }
        };
        ana_neya();
    }, []);

    return (
        <div className="card">
            <h2>Ustad Talika (Doctors)</h2>
            {daktars.map((ustad) => (
                <div key={ustad.id} style={{ border: '2px dashed yellow', margin: '5px', padding: '5px' }}>
                    <h3 onClick={() => setUstadId(ustad.id)} style={{ cursor: 'pointer' }}>
                        {ustad.naam} - {ustad.bidya}
                    </h3>
                    <p>{ustad.faka_ache ? "Faka Ache (Available)" : "Busy"}</p>
                </div>
            ))}
        </div>
    );
}

export default DaktarTalika;
