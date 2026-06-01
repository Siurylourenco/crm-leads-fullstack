import { useEffect, useState } from 'react';

function App() {
  const [leads, setLeads] = useState([]);

  // Função para buscar os dados lá na sua API Python
  useEffect(() => {
    fetch("http://127.0.0.1:8000/leads")
      .then(res => res.json())
      .then(data => setLeads(data))
      .catch(error => console.error("Erro ao buscar leads:", error));
  }, []);

  return (
    <div style={{ padding: '20px' }}>
      <h1>Dashboard de Leads</h1>
      <table border="1" style={{ width: '100%', textAlign: 'left' }}>
        <thead>
          <tr>
            <th>Nome</th>
            <th>Email</th>
            <th>Status</th>
          </tr>
        </thead>
        <tbody>
          {leads.map(lead => (
            <tr key={lead.id}>
              <td>{lead.nome}</td>
              <td>{lead.email}</td>
              <td>{lead.status}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export default App;