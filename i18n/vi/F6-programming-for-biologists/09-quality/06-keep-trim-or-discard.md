---
title: Giữ, cắt hay bỏ ra
source: content/F6-programming-for-biologists/09-quality/06-keep-trim-or-discard.md
source_hash: "8137769e"
translator: agent:f6-ch09
reviewed_by: ""
---

Một người nấu ăn lựa một rổ táo. Một quả vào bát nguyên như thế. Một quả có đốm nâu, và người ấy khoét đốm đi. Một quả bị thối và được đem cho gà. Bạn có một rổ 1 000 đoạn đọc của một virus. Bạn cần một quy tắc nói đoạn nào thuộc loại nào, viết ra trước khi nhìn vào kết quả.

## Quy tắc

Quy tắc của chúng ta có ba quyết định, mỗi quyết định có lí do riêng.

Thứ nhất, cắt trước khi xét. Phần đứng sau adapter không phải virus, nên mức ngờ của nó không được tính vào đoạn đọc. Thứ hai, một đoạn đọc phải giữ lại ít nhất 25 chữ cái. Một hàng chữ cái ngắn có thể khớp với một hệ gene do ngẫu nhiên: chỉ có 64 hàng ba chữ cái khác nhau, nên ba chữ cái bất kì có mặt khắp virus. Với 25 chữ cái thì có $4^{25}$ hàng, khoảng một số 1 với mười lăm số 0, nên một chỗ khớp không phải là tình cờ. Thứ ba, số chữ cái sai kì vọng phải nhỏ hơn 1. Khi đó một đoạn đọc có trung bình ít hơn một lỗi.

::: algorithm alg:f6-09-cut-then-judge (Cắt trước, xét sau)
1. Tìm các chữ cái đầu của adapter trong đoạn đọc. Nếu có, cắt đoạn đọc ngay trước chúng, và cắt hàng kí hiệu ở cùng chỗ ấy.
2. Nếu còn ít hơn 25 chữ cái, để riêng đoạn đọc.
3. Đổi từng kí hiệu còn lại thành xác suất, rồi cộng các xác suất.
4. Nếu tổng nhỏ hơn 1, giữ đoạn đọc. Nếu không, để riêng nó.
5. Ghi lại mỗi bước đã lấy đi bao nhiêu đoạn đọc, và đừng bao giờ xoá tệp ban đầu.
:::

## Bằng tay

Ba đoạn đọc, một ví dụ với các con số tự đặt. Đoạn thứ hai giống đoạn đọc 171.

| Đoạn đọc | Số chữ cái | Adapter bắt đầu ở | Còn lại sau khi cắt | Tổng các xác suất còn lại | Quyết định |
| --- | --- | --- | --- | --- | --- |
| P | 154 | không có | 154 | 0,4 | giữ |
| Q | 154 | chữ cái 61 | 60 | 0,1 | giữ 60 chữ cái |
| R | 154 | chữ cái 11 | 10 | 0,01 | để riêng, quá ngắn |

Trước khi cắt, đoạn đọc Q có tổng là 2,3, vì các chữ cái kém ở sau adapter. Một quy tắc không có bước 1 sẽ làm mất nó.

## Chương trình

```go file=examples/F6/c09keep/main.go region=cut
const adapter = "CTGTCTCTTATA"

// cutAdapter gives the part of the read before the adapter.
func cutAdapter(r read) read {
    place := strings.Index(r.letters, adapter)
    if place < 0 {
        return r // this read has no adapter
    }
    r.letters = r.letters[:place]
    r.scores = r.scores[:place]
    return r
}

// good is our rule: at least 25 letters, and fewer wrong letters
// to expect than the limit.
func good(r read, limit float64) bool {
    return len(r.letters) >= 25 && wrongLetters(r.scores) < limit
}
```

`strings.Index` cho chỉ số nơi adapter bắt đầu, hoặc -1 khi nó không có ở đó. *Slice* `r.letters[:place]` giữ mọi chữ cái đứng trước chỉ số này. *Struct* `r` là một bản sao, nên đoạn đọc trong *slice* lớn của chương trình vẫn như cũ (Chương 4, Hàm).

Hai dòng làm ngắn đoạn đọc luôn đi cùng nhau. Nếu quên dòng thứ hai, mức ngờ của adapter được cộng vào một đoạn đọc không còn adapter nữa. Không có thông báo nào hiện ra.

Bây giờ hãy cho chương trình đếm các đoạn đọc mà quy tắc giữ lại, có và không có bước 1, với ba giới hạn.

```text file=examples/F6/c09keep/session.txt region=run
$ go run . lambda-reads.fastq
limit   whole reads   adapter cut first
  0.5           663                 916
  1.0           768                 954
  2.0           958                 979
```

Hãy đọc hàng giữa. Nếu bạn xét cả đoạn đọc, 768 trong 1 000 đoạn đạt. Nếu bạn cắt trước, 954 đoạn đạt. Ta đã hỏi về đúng những chữ cái cần hỏi, và 186 đoạn đọc quay lại.

Sau khi cắt, giới hạn 0,5 và giới hạn 2 chỉ chênh nhau 63 đoạn đọc. Vậy việc chọn giới hạn ít quan trọng hơn bạn có thể lo. Dù thế, hãy ghi nó vào báo cáo.

**Đổi một dòng.** Trong `good`, viết 100 vào chỗ 25. Bây giờ những đoạn đọc nào rơi ra, và con số cho cả đoạn đọc có đổi không?

::: pitfall pit:f6-09-poor-is-not-foreign (Điểm cao không nói chữ cái ấy của ai)
Các chữ cái của adapter có điểm tốt, thường trên 35, vì máy đọc chúng tốt. Một quy tắc chỉ nhìn vào điểm sẽ giữ chúng lại. Điểm trả lời câu hỏi "Máy có đọc đúng chữ cái này không?" Nó không trả lời "Chữ cái này có phải của virus không?"
:::

::: check chk:f6-09-order
Vì sao thứ tự các bước quan trọng? Hãy nói điều gì xảy ra với một đoạn đọc như Q khi bạn xét trước rồi mới cắt.
:::
