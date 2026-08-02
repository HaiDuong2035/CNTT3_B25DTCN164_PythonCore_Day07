from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class BookInfo(BaseModel):
    ten_sach: str
    tac_gia: str
    nam_xuat_ban: int
    so_luong: int

class BookModel(BookInfo):
    id: int

danh_sach_sach = [
    {
        "id": 1,
        "ten_sach": "Sach A",
        "tac_gia": "Tac gia A",
        "nam_xuat_ban": 2000,
        "so_luong": 5
    },
    {
        "id": 2,
        "ten_sach": "Sach B",
        "tac_gia": "Tac gia B",
        "nam_xuat_ban": 2001,
        "so_luong": 10
    },
    {
        "id": 3,
        "ten_sach": "Sach C",
        "tac_gia": "Tac gia C",
        "nam_xuat_ban": 2002,
        "so_luong": 15
    }
]

@app.post('/api/v1/books')
def create_book(book_info: BookInfo):
    if danh_sach_sach:
        auto_id = danh_sach_sach[-1]['id'] + 1
    else:
        auto_id = 1
    new_book = BookModel(
        id=auto_id,
        ten_sach=book_info.ten_sach,
        tac_gia=book_info.tac_gia,
        nam_xuat_ban=book_info.nam_xuat_ban,
        so_luong= book_info.so_luong
    ).model_dump()
    danh_sach_sach.append(new_book)
    return new_book

@app.get('/api/v1/books')
def get_all_book():
    return danh_sach_sach

@app.get('/api/v1/books/{book_id}')
def get_book(book_id: int):
    for book in danh_sach_sach:
        if book['id'] == book_id:
            return book
    raise HTTPException(404, f'Không tìm thấy sách với id: {book_id}')

@app.put('/api/v1/books/{book_id}')
def update_book(book_id: int, new_info: BookInfo):
    for book in danh_sach_sach:
        if book['id'] == book_id:
            book['ten_sach'] = new_info.ten_sach
            book['tac_gia'] = new_info.tac_gia
            book['nam_xuat_ban'] = new_info.nam_xuat_ban
            book['so_luong'] = new_info.so_luong
            return book
    raise HTTPException(404, f'Không tìm thấy sách với id: {book_id}')

@app.delete('/api/v1/books/{book_id}')
def get_book(book_id: int):
    for i, book in enumerate(danh_sach_sach):
        if book['id'] == book_id:
            return danh_sach_sach.pop(i)
    raise HTTPException(404, f'Không tìm thấy sách với id: {book_id}')