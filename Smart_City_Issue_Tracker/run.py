
"""
Κεντρικό Αρχείο Εκκίνησης (Entry Point) του REST API (Backend).
Αυτό το αρχείο αναλαμβάνει να εκκινήσει τον εξυπηρετητή (server) του Flask,
ώστε να αρχίσει να δέχεται τα αιτήματα (HTTP requests) των πολιτών.
"""
# Εισαγωγή της ήδη ρυθμισμένης εφαρμογής Flask από το αρχείο των διαδρομών (routes)
from src.api.routes import app

if __name__ == "__main__":
    print("🚀 Ο Server ξεκινάει! Περιμένει αναφορές στο http://127.0.0.1:5000")
    app.run(debug=True, host="0.0.0.0", port=5000)