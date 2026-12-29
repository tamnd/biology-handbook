---
title: Python đặt cạnh Go
source: content/F6-programming-for-biologists/14-reading-python/02-python-beside-go.md
source_hash: "4e871306"
translator: agent:f6-ch14
reviewed_by: ""
---

Lấy một đoạn DNA ngắn, ATGCGC. Ở Chương 4, Hàm, bạn đã viết một hàm Go cho biết phần nào của các chữ cái là G hoặc C. Hai trong sáu chữ là G và hai chữ là C, nên tỉ lệ là 4/6, khoảng 0,67. Đây là cùng hàm ấy trong Python, như một đồng nghiệp có thể gửi cho bạn:

```python file=examples/F6/c14bases/bases.py.txt region=gc
def gc_fraction(sequence):
    """Share of the letters G and C in a sequence."""
    count = 0
    for letter in sequence:
        if letter == "G" or letter == "C":
            count = count + 1
    return count / len(sequence)


print(gc_fraction("ATGCGC"))
```

```text file=examples/F6/c14bases/session.txt region=gc
$ python3 bases.py
0.6666666666666666
```

Bạn đọc được gần hết. Có ba thứ trông lạ: không có dấu ngoặc nhọn, không có kiểu của các giá trị, và một dòng chữ trong ba dấu ngoặc kép đứng bên trong hàm. Hãy đọc từng dòng.

| Dòng | Cái máy làm gì | Trong Go |
| --- | --- | --- |
| `def gc_fraction(sequence):` | cất một hàm dưới cái tên này; dấu hai chấm mở phần thân của nó | `func gcFraction(sequence string) (float64, error) {` |
| `"""Share of ..."""` | không làm gì; dòng chữ này nói cho người đọc biết hàm làm gì | lời chú thích phía trên `func` |
| `for letter in sequence:` | lấy từng chữ cái, chữ này sau chữ kia | `for _, letter := range sequence {` |
| `if ... or ...:` | hỏi hai câu, và đi vào khi một câu trả lời là có | `if ... \|\| ... {` |
| `return count / len(sequence)` | trả lại tỉ lệ và rời khỏi hàm | `return float64(count) / float64(len(sequence)), nil` |

Hai số nguyên ở dòng cuối không cần chuyển kiểu, vì trong Python dấu `/` luôn cho một số có dấu thập phân [@pythontutorial2026]. Trong Go, `7 / 2` là 3. Trong Python, `7 / 2` là 3,5, còn dấu `//` chia lấy số nguyên: `7 // 2` là 3.

## Khoảng trống bên trái làm việc

Các dấu ngoặc nhọn đâu rồi? Trong Go, ngoặc nhọn cho biết những dòng nào thuộc về vòng lặp, còn `gofmt` đẩy các dòng sang phải cho dễ nhìn. Trong Python, chính việc đẩy sang phải là dấu hiệu. Mọi dòng đứng lùi vào bằng nhau dưới một dấu hai chấm thì thuộc về nhau [@pythontutorial2026].

Vì thế một khoảng trống có thể làm đổi kết quả. Một đồng nghiệp dời một dòng, và hàm trông gần như cũ:

```python file=examples/F6/c14bases/early.py.txt region=early
for letter in sequence:
    if letter == "G" or letter == "C":
        count = count + 1
    return count / len(sequence)
```

Từ `return` bây giờ đứng bên trong vòng lặp. @fig:f6-14-indent đi theo cả hai bản dọc theo đoạn DNA.

::: figure fig:f6-14-indent {fig=f6-14-indent width=1 alt="Hai dải có các chữ A, T, G, C, G, C. Ở dải a, số đếm dưới các chữ đi từ 0, 0, 1, 2, 3 đến 4, và kết quả là 4/6, hay 0.67. Ở dải b chỉ có chữ đầu tiên đậm, với số đếm 0, và kết quả là 0/6, hay 0.0."}
Một dòng, hai chỗ đứng. Ở (a), hàm đếm cả sáu chữ rồi mới trả về. Ở (b), nó trả về ngay trong lượt đầu của vòng lặp, sau chữ A, và không bao giờ gặp năm chữ còn lại.
:::

Chương trình cho `0.0` và không có thông báo lỗi. Với DNA GTGCGC nó cho 1/6, vì chữ đầu tiên là G. Tỉ lệ G và C bằng không là điều có thể xảy ra ở một đoạn ngắn, nên con số không có vẻ sai. Chỉ một ca bạn đã làm bằng tay mới để lộ lỗi. Vì thế Chương 6, Kiểm thử, đứng trước chương này.

::: check chk:f6-14-empty-loop
Hàm có lỗi này cho gì với một văn bản trống? Hãy đi theo các dòng. Phần thân của vòng lặp chạy bao nhiêu lần, và dòng nào đến sau nó?
:::

## Đọc lỗi từ dưới lên

Bây giờ hàm đúng nhận một văn bản trống, `gc_fraction("")`. Trong Go, bạn đã viết một `if` cho trường hợp này và trả về một lỗi. Hàm Python không có dòng nào như thế:

```text file=examples/F6/c14bases/session.txt region=empty
$ python3 empty.py
Traceback (most recent call last):
  File "/home/reader/bases/empty.py", line 10, in <module>
    print(gc_fraction(""))
          ~~~~~~~~~~~^^^^
  File "/home/reader/bases/empty.py", line 7, in gc_fraction
    return count / len(sequence)
           ~~~~~~^~~~~~~~~~~~~~~
ZeroDivisionError: division by zero
```

Các hàm Python hiếm khi trả về một lỗi bên cạnh giá trị của chúng. Khi có điều gì không thể làm tiếp, chương trình dừng ngay tại chỗ và in ra lá thư dài này, gọi là *traceback* (dấu vết của các lời gọi). Hãy bắt đầu từ dòng cuối. Nó nói chuyện gì đã xảy ra: một phép chia cho không. Các dòng phía trên nói chuyện xảy ra ở đâu, và chỗ gần nhất đứng thấp nhất [@pythontutorial2026].

1. Dòng cuối: `ZeroDivisionError`. Có thứ gì đó bị chia cho không.
2. Phía trên nó: ở dòng 7, trong hàm `gc_fraction`, các dấu dưới dòng chữ chỉ vào `count / len(sequence)`. Vậy chiều dài đã bằng 0.
3. Cao hơn nữa: dòng 10 đã gọi hàm, với `""`.

Ba điều, từ dưới lên trên: chuyện gì, ở đâu, và ai đã gọi. Traceback từ một thư viện lớn có thể dài bốn mươi dòng. Cách đọc vẫn thế. Hãy nhìn dòng cuối trước, rồi đi lên đến dòng thấp nhất thuộc về tệp của chính bạn.

## Bốn điều nhỏ cần biết

**Danh sách.** `masses.append(3250.0)` đặt thêm một giá trị vào cuối danh sách `masses`. Chỗ đầu tiên mang số 0, và `masses[0:2]` cho các chỗ 0 và 1, cả hai điều đều như trong Go.

**Từ điển.** Thứ mà Go gọi là *map* thì ở đây gọi là từ điển, và nó đứng trong ngoặc nhọn: `birds = {"Adelie": 151}`. Hãy hỏi một cái tên không có trong đó. Go cho bạn 0. Python dừng lại với một `KeyError`. Khi bạn muốn có số không cho trường hợp này, bạn phải nói ra: `birds.get("Gentoo", 0)`.

**Không có giá trị.** `None` là giá trị cho "không có gì", và nó đóng vai của `nil`. Một hàm kết thúc mà không có `return` thì trả về `None`.

**Hai cái tên, một danh sách.** Sau `same = masses` vẫn chỉ có một danh sách, và bây giờ nó có hai cái tên [@pythontutorial2026]. Nếu bạn thêm một giá trị qua `same`, bạn thấy nó cả qua `masses`. Bạn đã gặp một cái bẫy giống thế trong Go, khi hai *slice* có chung một dãy hộp.

::: check chk:f6-14-two-names
Một chương trình ghi `masses = [3750.0, 3800.0]`, rồi `heavy = masses`, rồi `heavy.append(5000.0)`. `len(masses)` cho gì?
:::

Có một khác biệt lớn không hiện ra trên trang. Trình biên dịch của Go đọc cả chương trình trước khi dòng đầu tiên chạy, và từ chối một phép cộng giữa văn bản và số. Python chỉ tìm thấy lỗi như thế khi nó đi đến dòng ấy. Một dòng sai nằm trong một `if` có thể ngủ yên nhiều tháng. Vì vậy, một chương trình Python chạy xong mà không kêu ca gì mới chỉ nói lên điều gì đó về những dòng nó đã chạy.
