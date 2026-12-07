from database.DB_connect import DBConnect
from model.stazione import Stazione
from model.tratta import Tratta

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO
    @staticmethod
    def get_all_stazioni():
        conn = DBConnect.get_connection()
        result = []
        if conn is None:
            print("Errore di connessione al database.")
            return result

        cursor = conn.cursor(dictionary=True)
        query = "SELECT * FROM stazione ORDER BY id"
        cursor.execute(query)

        for row in cursor:
            result.append(Stazione(
                id=row["id"],
                nome=row["nome"],
                localita=row["localita"],
                altitudine=row["altitudine"],
                binari=row["binari"],
                attiva=row["attiva"]
            ))

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_tratte_fino_ad_anno(year: int):
        conn = DBConnect.get_connection()
        result = []
        if conn is None:
            print("Errore di connessione al database.")
            return result

        cursor = conn.cursor(dictionary=True)
        query = "SELECT * FROM tratta WHERE anno <= %s"
        cursor.execute(query, (year,))

        for row in cursor:
            result.append(Tratta(
                id=row["id"],
                id_stazione1=row["id_stazione1"],
                id_stazione2=row["id_stazione2"],
                distanza=float(row["distanza"]),
                tipo=row["tipo"],
                durata=row["durata"],
                anno=row["anno"]
            ))

        cursor.close()
        conn.close()
        return result


