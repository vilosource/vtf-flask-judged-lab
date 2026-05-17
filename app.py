from flask import Flask, jsonify, request

app = Flask(__name__)

cargo_store = {}
next_id = 1


@app.route('/')
def index():
    return jsonify({
        "service": "Interstellar Cargo Manifest",
        "version": "1.0.0",
        "tagline": "Tracking cargo across the galaxy"
    })


@app.route('/health')
def health():
    return jsonify({"status": "ok"})


@app.route('/cargo', methods=['GET'])
def list_cargo():
    destination = request.args.get('destination')
    records = list(cargo_store.values())
    if destination:
        records = [r for r in records if r['destination'] == destination]
    return jsonify(records)


@app.route('/cargo', methods=['POST'])
def create_cargo():
    global next_id
    data = request.get_json()

    if not data or 'name' not in data:
        return jsonify({"error": "Missing required field: name"}), 400

    if 'mass_kg' not in data or data['mass_kg'] <= 0:
        return jsonify({"error": "mass_kg must be greater than 0"}), 400

    record = {
        'id': next_id,
        'name': data['name'],
        'mass_kg': data['mass_kg'],
        'destination': data.get('destination', '')
    }
    cargo_store[next_id] = record
    next_id += 1

    return jsonify(record), 201


@app.route('/cargo/<int:cargo_id>', methods=['GET'])
def get_cargo(cargo_id):
    if cargo_id not in cargo_store:
        return jsonify({"error": "Cargo not found"}), 404
    return jsonify(cargo_store[cargo_id])


@app.route('/cargo/<int:cargo_id>', methods=['PUT'])
def update_cargo(cargo_id):
    if cargo_id not in cargo_store:
        return jsonify({"error": "Cargo not found"}), 404

    data = request.get_json()
    if not data:
        return jsonify({"error": "No data provided"}), 400

    record = cargo_store[cargo_id]

    if 'name' in data:
        record['name'] = data['name']
    if 'mass_kg' in data:
        if data['mass_kg'] <= 0:
            return jsonify({"error": "mass_kg must be greater than 0"}), 400
        record['mass_kg'] = data['mass_kg']
    if 'destination' in data:
        record['destination'] = data['destination']

    return jsonify(record)


@app.route('/cargo/<int:cargo_id>', methods=['DELETE'])
def delete_cargo(cargo_id):
    if cargo_id not in cargo_store:
        return jsonify({"error": "Cargo not found"}), 404
    del cargo_store[cargo_id]
    return '', 204