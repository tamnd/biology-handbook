---
title: Tóm tắt
source: content/F6-programming-for-biologists/09-quality/summary.md
source_hash: "514e95a9"
translator: agent:f6-ch09
reviewed_by: ""
---

- Máy đọc DNA bằng cách dựng một mạch đối tác trên hàng trăm bản sao cùng lúc, mỗi vòng một chữ cái. Đoạn đọc là hàng chữ cái của một đoạn DNA (@sec:how-a-machine-reads-dna).
- Tệp FASTQ có bốn dòng cho mỗi đoạn đọc: tên, các chữ cái, dấu cộng, các kí hiệu. Dấu `@` cũng có thể đứng trong dòng điểm (@sec:four-lines-for-each-read).
- Mã của kí hiệu trừ 33 là điểm Phred, và điểm là $Q = -10 \log_{10} p$. Thêm mười điểm, thêm một số 0 (@sec:a-letter-for-a-doubt).
- Để biết một đoạn đọc có bao nhiêu chữ cái sai, hãy đổi từng điểm thành xác suất rồi cộng các xác suất. Điểm trung bình che mất các chữ cái kém, là những chữ quan trọng nhất (@sec:add-chances-not-scores).
- Mức ngờ tăng dọc theo đoạn đọc. Các bản sao lệch nhịp, và sau một đoạn DNA ngắn, máy đọc sang adapter rồi tới nhiễu (@sec:doubt-along-the-read).
- Cắt adapter trước, rồi mới xét. Viết quy tắc ra, và đếm mỗi bước đã lấy đi bao nhiêu (@sec:keep-trim-or-discard).
- Một quy tắc có cái giá của nó: mất 167 đoạn đọc tốt với thứ tự này của các bước, mất 5 với thứ tự kia. Lỗi thì tản mát, còn thay đổi trong DNA thì nhất trí (@sec:does-the-read-fit-the-genome).
- Sinh vật sao chép DNA tốt hơn nhiều so với máy đọc nó, nên mỗi chỗ được đọc nhiều lần (@sec:read-quality-across-scales).

Bây giờ bạn có thể đọc một tệp các đoạn đọc trình tự, giữ các đoạn tốt theo một quy tắc mà bạn bảo vệ được, và nói mình đã mất bao nhiêu. Chương trình cột mốc của phần này cũng làm thế: nó đếm những gì nó bỏ ra và nói vì sao.

@fig:f6-09-summary đặt cả chương vào một bức hình.

::: figure fig:f6-09-summary {fig=f6-09-summary width=1 alt="Sáu chữ cái của một đoạn đọc tự đặt, mỗi chữ có kí hiệu, điểm và xác suất sai vẽ thành một cột đỏ. Các cột đổ đầy một chiếc cốc tới 0,61 của một chữ cái sai. Có nhỏ hơn một không? Nếu có, đoạn đọc được giữ và được so với hệ gene của virus, nếu không, nó được để riêng."}
Từ một kí hiệu tới một quyết định. Hãy che các con số, và tính 0,61 từ sáu kí hiệu.
:::

## Thuật ngữ mới

| Thuật ngữ mới | Mục |
| --- | --- |
| đoạn đọc trình tự | @sec:how-a-machine-reads-dna |
| định dạng FASTQ | @sec:four-lines-for-each-read |
| điểm Phred | @sec:a-letter-for-a-doubt |
| adapter | @sec:doubt-along-the-read |

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $p$ | xác suất một chữ cái của đoạn đọc bị sai | @sec:a-letter-for-a-doubt |
| $Q$ | điểm Phred của một chữ cái | @sec:a-letter-for-a-doubt |
| $L$ | độ dài của một trình tự, tính bằng chữ cái | @sec:add-chances-not-scores |

## Nhớ lại

Gập sách lại và trả lời trên giấy.

::: check chk:f6-09-recall
1. Bốn dòng của một đoạn đọc trong tệp FASTQ chứa gì?
2. Một chữ cái có điểm 30. Xác suất nó bị sai là bao nhiêu?
3. Vì sao bạn không được lấy trung bình các điểm của một đoạn đọc?
4. Nêu hai lí do vì sao phần cuối của một đoạn đọc kém hơn phần giữa.
5. Vì sao bạn cắt adapter trước khi xét đoạn đọc?
6. Một chữ cái khác với hệ gene trong tệp. Điều gì khiến bạn tin rằng chính DNA đã thay đổi?
7. *Slice* và *map* khác nhau thế nào? (Chương 5, Nhiều thứ cùng lúc.)
8. Vì sao hai mẫu hạt đậu lấy từ cùng một ngăn kéo có trung bình khác nhau? (Tập F4.)
:::
