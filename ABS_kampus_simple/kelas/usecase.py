from .repo import RepoKelas

class UsecaseKelas:

    def getAll():
        data = RepoKelas.getAll()
        return {"code": 200, "message": "Berhasil", "data": data}

    def getSingle(kode):
        data = RepoKelas.getSingle(kode)
        return {"code": 200, "message": "Berhasil", "data": data}

    def post(nama_kelas, matakuliah_kode):
        new_id = RepoKelas.insert(nama_kelas, matakuliah_kode)
        return {"code": 200, "message": "Berhasil tambah", "id": new_id}

    def update(kode, nama_kelas, matakuliah_kode):
        RepoKelas.update(kode, nama_kelas, matakuliah_kode)
        return {"code": 200, "message": "Berhasil update"}

    def delete(kode):
        RepoKelas.delete(kode)
        return {"code": 200, "message": "Berhasil hapus"}
