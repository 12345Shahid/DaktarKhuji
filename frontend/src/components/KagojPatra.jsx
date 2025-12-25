import React, { useState } from 'react';

function KagojPatra({ ustadId }) {
    const [naam, setNaam] = useState('');
    const [somoy, setSomoy] = useState('');

    const joma_dao = async () => {
        if (!ustadId) {
            alert("Age Ustad select koro (Select a doctor first)!");
            return;
        }

        const data = {
            patient_name: naam,
            time: somoy,
            doctor_id: ustadId
        };

        try {
            const jobab = await fetch('http://127.0.0.1:8000/api/book/', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(data)
            });
            
            if (jobab.ok) {
                alert("Kaj hoise! Appt booked.");
            } else {
                alert("Kaj hoyni (Failed).");
            }
        } catch (jhamela) {
            console.error(jhamela);
        }
    };

    return (
        <div className="card">
            <h2>Dorkar Asche (Booking Form)</h2>
            <p>Selected Ustad ID: {ustadId || "None"}</p>
            <input 
                type="text" 
                placeholder="Tomar Naam (Your Name)" 
                value={naam} 
                onChange={(e) => setNaam(e.target.value)}
                style={{ display: 'block', margin: '10px 0', padding: '10px' }}
            />
            <input 
                type="datetime-local" 
                value={somoy} 
                onChange={(e) => setSomoy(e.target.value)}
                style={{ display: 'block', margin: '10px 0', padding: '10px' }}
            />
            <button onClick={joma_dao}>Book Appointment</button>
        </div>
    );
}

export default KagojPatra;
