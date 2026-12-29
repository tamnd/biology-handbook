---
title: Lời giải
source: content/F6-programming-for-biologists/14-reading-python/solutions.md
source_hash: "323ffd50"
translator: agent:f6-ch14
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

::: answer chk:f6-14-ready
1. 4/6, khoảng 0,67, và không có lỗi. Với một văn bản trống, nó trả về một lỗi, vì tỉ lệ của một thứ không có gì thì không có giá trị.
2. Số 2. Các chỗ mang số 0, 1 và 2.
3. Nó lấy các giá trị của *slice*, cái này sau cái kia, và đặt từng cái vào hộp `mass`. Dấu `_` bỏ số của chỗ đi.
4. 10 800 / 3 = 3 600 g. Bạn chia cho ba, số con chim có khối lượng.
:::

## Tự kiểm tra

::: answer chk:f6-14-next-morning
Dưới ô 3 bạn thấy `3600.0`, vì tệp giữ các kết quả. Bộ nhớ thì đã mất. Ô 3 cho một `NameError`, lần này là với `with_bag`, cái tên đầu tiên mà nó cần.
:::

::: answer chk:f6-14-empty-loop
Nó cho `None`. Phần thân của vòng lặp chạy không lần nào, nên không bao giờ tới được `return` của nó. Sau vòng lặp không còn dòng nào, và một hàm kết thúc mà không có `return` thì cho `None`.
:::

::: answer chk:f6-14-two-names
3. Có một danh sách với hai cái tên. Python không tạo bản sao khi một danh sách nhận cái tên thứ hai.
:::

::: answer chk:f6-14-which-birds
`[3750. 3250.]`. Con chim 3 800 g ở lại bên ngoài, vì 3 800 không nhỏ hơn 3 800.
:::

::: answer chk:f6-14-flipper
`[MASS]` ở dòng có `groupby` trở thành `[FLIPPER]`. Con số cạnh `Gentoo` bây giờ là một chiều dài, 217,2 mm.
:::

::: answer chk:f6-14-three-times
Các số lượt chạy 1, 4 và 5, và số trung bình `3300.0 g`. Chiếc túi bị trừ ba lần: 3 750 - 450 = 3 300.
:::

::: answer chk:f6-14-the-letter-n
Nó cho 2/6, vì `len` đếm cả hai chữ N. Trong bốn chữ đọc được, hai chữ là G hoặc C, nên phần lớn các nhà sinh học muốn 2/4. Bài kiểm thử là `assert gc_fraction("ATGCNN") == 2 / 4`. Dù bạn chọn cách nào, hãy viết nó ra: hàm làm gì với N là một quyết định.
:::

## Nhớ lại

::: answer chk:f6-14-recall
1. Cái tên nói ra đơn vị, nên không ai lỡ cộng g với kg.
2. Nhờ giá trị thứ hai: trong `v, ok := m[k]`, giá trị `ok` là `false`.
3. Nó cho thấy bài kiểm thử có thể hỏng. Một bài kiểm thử vẫn qua khi lỗi đang nằm đó thì không nhìn vào lỗi ấy.
4. Để mỗi quyết định có thể được thấy, được đổi và được làm lại từ cùng một điểm bắt đầu.
5. 1 phần trăm, một chữ trong một trăm chữ.
6. Bạn có thể rút lại đúng những số ngẫu nhiên ấy, và nhờ thế lặp lại một lần chạy.
7. Tính trung bình, con chim cánh cụt có cánh chèo dài hơn thì nặng hơn khoảng 497 g. Điều này không nói gì chắc chắn về một cặp chim cụ thể.
:::

## Các bài tập

::: answer exr:f6-14-three-orders
Các kết quả là 7, 19 và 3. Trang thứ ba có các số lượt chạy 1, 3 và 2.
:::

::: solution exr:f6-14-three-orders
Thứ tự 1: `x` đi từ 2 đến 6, và 6 + 1 = 7. Thứ tự 2: 2, 6, 18, và 18 + 1 = 19. Thứ tự 3: lệnh in đến khi `x` vẫn là 2, nên nó cho 3, và lượt cuối làm `x` thành 6 mà không in gì.
:::

::: answer exr:f6-14-from-python-to-go
1. `for _, mass := range masses {`. 2. `if mass > 3500 && mass < 4500 {`. Ba dòng còn lại thêm một giá trị, đếm số chim, và tính một tỉ lệ.
:::

::: solution exr:f6-14-from-python-to-go
Dòng 1 lấy từng khối lượng một trong danh sách. Dòng 2 đi vào khi cả hai câu trả lời là có. Dòng 3 đặt thêm một giá trị vào cuối danh sách, và không ai phải viết `masses =` ở phía trước. Dòng 4 cho số giá trị, hoặc số hàng. Dòng 5 lấy số đếm của G, hoặc 0 khi từ điển không có G, rồi chia cho `n`.
:::

::: answer exr:f6-14-two-divisions
`3.5`, 3, `3.0` và -4. Go cho -3.
:::

::: solution exr:f6-14-two-divisions
Dấu `/` lúc nào cũng cho một số có dấu thập phân, kể cả với 6 / 2. Dấu `//` đi sang trái trên trục số: từ -3,5 đến -4. Go cắt bỏ phần đứng sau dấu thập phân: từ -3,5 đến -3. Với các cây thì không có mối nguy ấy, vì không cây nào mang số âm. Nhưng hãy đếm ô đất đầu tiên: khi cây được đánh số từ 1, ô đất 0 chỉ có chín cây, từ 1 đến 9.
:::

::: answer exr:f6-14-list-or-array
`[1, 2, 1, 2, 1, 2]`, rồi `[3 6]`, rồi `[1, 2, 3]`, rồi `[4 5]`.
:::

::: solution exr:f6-14-list-or-array
Danh sách là một hàng có thể đặt xuống thêm lần nữa và nối dài ra, nên `*` lặp lại nó và `+` nối hai danh sách. Mảng là một cột số, nên `*` và `+` làm tính trong từng hộp. Mảng khi được in ra không có dấu phẩy. Đó là một gợi ý nhỏ khi bạn đọc một kết quả.
:::

::: answer exr:f6-14-read-the-letter
1. Một cái tên không được tìm thấy trong từ điển, ở dòng 9, và dòng 14 đã yêu cầu nó. 2. Có một dấu cách sau chữ cái cuối: "Gentoo " là một văn bản khác. 3. Nó sẽ in 0 và chạy tiếp.
:::

::: solution exr:f6-14-read-the-letter
Dòng cuối cho thấy cái tên nằm trong dấu ngoặc, nhờ thế nhìn ra được dấu cách. Go cho giá trị không của kiểu với một cái tên không có trong *map*. Khi đó báo cáo nói có 0 con chim cánh cụt Gentoo, và không ai được cảnh báo. Chương trình Python dừng lại, và với những con chim cánh cụt thì đó là một ngày tốt hơn.
:::

::: answer exr:f6-14-share-of-heavy-birds
2 và `0.4`. "Hai trong năm con chim, tức 40 phần trăm, nặng hơn 4 000 g."
:::

::: solution exr:f6-14-share-of-heavy-birds
Các câu trả lời là False, False, False, True và True. `True` tính là 1, nên tổng là 2, và số trung bình là 2/5 = 0,4.
:::

::: answer exr:f6-14-margin
1. Ô thứ nhất, ô thứ tư, ô thứ hai, ô thứ ba. 2. Một ô nào đó đã chạy ở lượt số 3, rồi sau đó chạy lại hoặc bị xoá. 3. Không.
:::

::: solution exr:f6-14-margin
Ô cuối đã chạy ở lượt số 2, trước các ô mang số 4 và 5. Đồ thị của nó cho thấy những gì có trong bộ nhớ vào lúc ấy. Có thể đó là từ một bản cũ hơn của hai ô nằm trên nó. Trang sổ không cho bạn biết ô nào đã mang số 3: ô thứ hai hay ô thứ ba trong một lượt trước, hay một ô không còn nữa.
:::

::: answer exr:f6-14-sample-codes
`NA`, `null`, `None` và `n/a` đã thành lỗ hổng. Các mẫu nucleic acid biến mất khỏi phép đếm.
:::

::: solution exr:f6-14-sample-codes
`Na` và `none` không có trong danh sách của pandas nên giữ nguyên. Các lỗ hổng bị bỏ ra ngoài các nhóm, nên phép đếm không có dòng nào cho nucleic acid, và cũng không có thông báo nào. Trong chương trình, hãy đọc tệp với `keep_default_na=False`. Trong phòng thí nghiệm, hãy dùng những mã mà không thư viện nào coi là lỗ hổng và một đôi mắt mỏi vẫn phân biệt được, như `sodium` và `nucleic`.
:::

::: answer exr:f6-14-the-total
1. `total` là 3, 6 và 9 sau ba lượt. 2. `total = 0` ra đứng trước vòng lặp, sang trái bốn dấu cách. 3. Những danh sách mà hai số đầu cộng lại bằng 0, như 0, 0, 9.
:::

::: solution exr:f6-14-the-total
Mỗi lượt đặt hộp về 0 rồi cộng một giá trị, nên chỉ còn lại giá trị cuối cùng: 9 / 3 = 3,0. Tổng đúng là 18, và số trung bình là 6,0. Hàm có lỗi cho giá trị cuối chia cho 3. Đó chỉ là số trung bình khi giá trị cuối bằng cả tổng. Một bài kiểm thử có đúng một ca thuộc loại này, như `mean([0, 0, 9])`, vẫn sẽ qua.
:::

::: answer exr:f6-14-eight-of-a-hundred
1. 11,6 phần trăm chạy đến hết, và 8,5 phần trăm cho cùng kết quả. Trong những cuốn chạy đến hết, tỉ lệ này là 73 phần trăm. 2. Các con số không ủng hộ câu ấy.
:::

::: solution exr:f6-14-eight-of-a-hundred
1 203 / 10 388 = 0,116, 879 / 10 388 = 0,085, và 879 / 1 203 = 0,731. Một cuốn sổ dừng lại vì thiếu một thư viện hay một tệp không nói gì về việc kết quả của nó đúng hay sai. Nghiên cứu cũng không nói về toàn bộ sinh học: nó xem những bài báo có kèm sổ tay tính toán. Điều các con số cho thấy là phần lớn những kết quả này không thể được kiểm tra theo cách ấy.
:::

::: answer exr:f6-14-by-species-and-sex
1. `birds.groupby([kind, "Sex"])[MASS]`, và phần còn lại của dòng giữ nguyên. 2. 333 con chim. Chín con không có ghi giới tính. 3. Không, nhưng nó loại trừ một sơ suất ở một trong hai chương trình.
:::

::: solution exr:f6-14-by-species-and-sex
73 + 73 + 34 + 34 + 58 + 61 = 333, và 342 - 333 = 9. Ô `Sex` của chín con này ghi NA. `read_csv` biến nó thành lỗ hổng, và `groupby` bỏ ra những hàng có lỗ hổng ở tên nhóm. Không dòng nào của chương trình nói điều đó. Sáu số trung bình là các số của Chương 7. Nếu cả hai chương trình có chung một ý nghĩ sai, chúng cũng sẽ khớp nhau.
:::

::: answer exr:f6-14-two-spreads
1,225 với n = 3 và 1,0033 với n = 151. Từ n = 51 trở đi, chênh lệch nhỏ hơn 1 phần trăm.
:::

::: solution exr:f6-14-two-spreads
Hệ số là căn bậc hai của n / (n - 1). Với 3, nó là căn của 1,5. Với 151, nó là căn của 1,00667. Hệ số nhỏ hơn 1,01 khi n / (n - 1) nhỏ hơn 1,0201. Khi đó n - 1 lớn hơn 1 / 0,0201 = 49,75, và số nguyên n đầu tiên là 51.
:::

::: answer exr:f6-14-same-wrong-mean
Cả hai chương trình tính hai con chim không có khối lượng là 0 g. Trung bình của 342 con chim đã đo là 4 201,8 g.
:::

::: solution exr:f6-14-same-wrong-mean
4 201,8 × 342 / 344 = 4 177,4, và với nhiều chữ số thập phân hơn là 4 177,3. Con số 344 trong câu của họ để lộ lỗi: chỉ 342 con chim có khối lượng. Hai chương trình có chung ý nghĩ rằng lỗ hổng là số không. Một ca nhỏ làm bằng tay sẽ giúp được, ví dụ bốn con chim đầu tiên, 3 750, 3 800, 3 250 và NA, với trung bình 3 600 g.
:::

::: answer exr:f6-14-shared-list
1. Các số đọc đã trừ chiếc túi, giống hệt trong `work`. 2. `work = raw[0:3]` cho `work` những chiếc hộp riêng.
:::

::: solution exr:f6-14-shared-list
`work = raw` cho danh sách duy nhất ấy cái tên thứ hai, nên vòng lặp làm đổi các số đọc gốc. Một khúc của danh sách Python là một danh sách mới có bản sao của các giá trị. Trong Go, `raw[0:3]` là một *slice* thứ hai trên cùng dãy hộp, và các số đọc sẽ bị đổi. Ở đó bạn cần `copy`, hoặc `append` vào một *slice* trống. Mảng của numpy ở điểm này giống Go: một khúc của nó nhìn vào chính những chiếc hộp ấy [@numpydocs2026].
:::

::: answer exr:f6-14-nights-of-a-machine
Khoảng 300 ngày, và 22 máy.
:::

::: solution exr:f6-14-nights-of-a-machine
863 878 × 0,5 = 431 939 phút. Chia cho 60 rồi cho 24, được 300 ngày. Để xong trong 14 ngày, bạn cần 300 / 14 = 21,4, tức 22 máy, nếu không máy nào phải chờ máy nào.
:::

::: answer exr:f6-14-nine-birds
1. Giá trị 9: 10 800 / 9 = 1 200. 2. Không có số 2. 3. Một `NameError` với `birds`.
:::

::: solution exr:f6-14-nine-birds
Ai đó đã có một ô ghi `birds = 9`, chạy nó, rồi xoá nó. Cái tên ở lại trong bộ nhớ. Khoảng nhảy ở số 2 là dấu vết duy nhất. Sau một lần khởi động mới, cái tên không còn, và ô cuối dừng lại. Điều này tốt hơn con số sai, vì bây giờ ai cũng thấy một mẩu đã mất. Cách sửa là `len(masses)` thay cho `birds`: 10 800 / 3 = 3 600 g.
:::

::: answer exr:f6-14-page-of-the-stranger
1. Ô thứ hai, và mỗi lượt chạy bỏ đi hàng đầu tiên trong số còn lại. 2. Của chim cánh cụt quai mũ; ô ấy đã bị sửa và không được chạy lại. 3. `fillna(0)`. 4. Nhờ tình cờ.
:::

::: solution exr:f6-14-page-of-the-stranger
Các số ở lề là 1, 3, 4 và 5, nên một ô đã chạy hai lần. `table = table[1:]` ghi vào chính hộp của nó, và mỗi lượt chạy cắt đi một con chim thật. Lời chú thích về đơn vị là sai: hàng đầu tiên là một con chim cánh cụt. Khi ô cuối chạy, chữ của nó ghi "Chinstrap", và 3 733,1 g là số trung bình của loài ấy. `fillna(0)` biến lỗ hổng của một con chim Gentoo thành 0 g, vì thế 5 076,0 trở thành 5 035,1. Trang ghi 342 con chim vì 344 - 2 = 342: hai con chim thật đã bị cắt đi, và hai lỗ hổng đã được đếm. Đây là trang đã sửa:

```text file=examples/F6/c14notebook/session.txt region=repaired
$ python3 cells.py run repaired.ipynb all 2>/dev/null
[1]  import pandas as pd
     table = pd.read_csv("penguins-raw.csv")
[2]  birds = table.dropna(subset=["Body Mass (g)"])
     print(len(birds), "birds")
     out: 342 birds
[3]  kind = birds["Species"].str.startswith("Gentoo")
     print(round(birds["Body Mass (g)"][kind].mean(), 1), "g")
     out: 5076.0 g
```
:::

::: hint exr:f6-14-count-all-letters
Hãy bắt đầu với một từ điển trống, `counts = {}`. Trong vòng lặp, `counts.get(letter, 0)` cho số đếm đến lúc ấy, hoặc 0 với một chữ cái mới.
:::

::: answer exr:f6-14-count-all-letters
```python file=examples/F6/c14sol2/letters.py.txt region=letters
def count_letters(sequence):
    """How often each letter stands in a sequence."""
    counts = {}
    for letter in sequence:
        counts[letter] = counts.get(letter, 0) + 1
    return counts
```

Kiểm thử: `count_letters("")` là `{}`, và `count_letters("ATGCGC")` là `{"A": 1, "T": 1, "G": 2, "C": 2}`. Để có tỉ lệ, hãy cộng số đếm của G và C, rồi chia cho tổng của bốn số đếm. Khi tổng này bằng 0, hãy dừng lại với một thông báo.
:::

::: hint exr:f6-14-leaves-in-a-notebook
Hãy viết ô đọc các chiều dài trước, và đừng bao giờ ghi vào hộp ấy lần nữa. Lỗi khó tìm nhất là ô đã sửa mà không chạy lại.
:::

::: answer exr:f6-14-leaves-in-a-notebook
Không có một đáp án duy nhất. Cuốn sổ của bạn là tốt khi "khởi động lại và chạy tất cả" không đổi con số nào của nó, khi ca kiểm thử làm bằng tay đã qua, và khi mỗi số trung bình đứng cạnh đơn vị và số lá của nó. Bạn của bạn có thể tìm ra ô chạy hai lần nhờ lề trang, còn ô đã sửa thì chỉ tìm ra khi làm lại phép tính.
:::
