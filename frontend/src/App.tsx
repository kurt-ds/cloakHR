import { useState, useEffect } from 'react'
import './App.css'

interface StatusResponse {
  message: string,
  status: string,
}

function App() {
  const [data, setData] = useState<StatusResponse | null>(null);

  console.log(data);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const response = await fetch("http://localhost:8080");

        const json: StatusResponse = await response.json();

        setData(json);

      } catch (e) {
       console.error(e);
      }
    };

    fetchData();
  }, []);

/*  */
  return (
    <>
      <div className="bg-dark text-white text-3xl" >
        Hello World!
      </div>
    </>
  )
}

export default App
