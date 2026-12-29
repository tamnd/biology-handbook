---
title: Cộng xác suất, đừng cộng điểm
source: content/F6-programming-for-biologists/09-quality/04-add-chances-not-scores.md
source_hash: "0ba3775e"
translator: agent:f6-ch09
reviewed_by: ""
---

Bạn có một kí hiệu cho mỗi chữ cái. Nhưng một đoạn đọc 154 chữ cái đến từ một phage trong giọt nước, và bạn phải nói có hoặc không với cả đoạn. Vậy bạn cần một con số cho nó: nên chờ đợi bao nhiêu chữ cái sai trong đoạn đọc này? Nếu câu trả lời là 0,1, đoạn đọc nhiều khả năng là sạch. Nếu là 5 thì không.

Làm sao có con số ấy từ 154 điểm? Phần lớn mọi người lấy trung bình trước. Hãy thử với một trường hợp nhỏ.

## Bằng tay

Đây là hai đoạn đọc mười chữ cái, một ví dụ với các điểm tự đặt.

- Đoạn đọc A có điểm 20 dưới mỗi chữ cái.
- Đoạn đọc B có điểm 22 dưới chín chữ cái và điểm 2 dưới một chữ.

Trung bình của đoạn A là 20. Trung bình của đoạn B là $(9 \times 22 + 2)/10 = 200/10 = 20$. Bằng nhau. Nhưng hãy nhìn chữ cái kém của đoạn B. Điểm 2 nghĩa là xác suất $10^{-0.2} = 0.63$. Khả năng chữ cái này sai còn cao hơn khả năng nó đúng.

Bây giờ hãy đếm số chữ cái sai. Trong đoạn A, mỗi chữ cái sai với xác suất 0,01, nên mười chữ cái mang lại $10 \times 0.01 = 0.10$ chữ sai. Trong đoạn B, chín chữ tốt mang lại $9 \times 0.0063 = 0.057$, và chữ kém mang lại 0,63. Cộng lại là 0,69, gần gấp bảy lần. @fig:f6-09-same-average cho thấy cả hai.

::: figure fig:f6-09-same-average {fig=f6-09-same-average width=1 alt="Hai đoạn đọc mười chữ cái. Đoạn A có điểm 20 và một ô vuông đỏ tí xíu trên mỗi chữ. Đoạn B có điểm 22 trên chín chữ và điểm 2 trên chữ thứ bảy, chữ này có một ô vuông đỏ lớn. Cả hai có điểm trung bình 20. Chiếc cốc của đoạn A chứa 0,10 chữ cái sai, cốc của đoạn B chứa 0,69."}
Cùng điểm trung bình, mà mức ngờ gấp bảy lần. Diện tích của một ô vuông đỏ là xác suất chữ cái ấy sai. Chiếc cốc gom mọi ô vuông của một đoạn đọc.
:::

Vì sao ta được phép cộng các xác suất? Hãy nghĩ tới hạt đậu. Một chiếc túi có một hạt đỏ trong một trăm hạt cho trung bình 0,01 hạt đỏ mỗi lần rút. Một lần rút từ chiếc túi có 63 hạt đỏ trong một trăm hạt cho thêm 0,63. Bạn cộng những gì mỗi lần rút mang lại, và các túi khác nhau cũng không sao. Tổng này là [[expected-number>|số lượng kì vọng]] của hạt đỏ. Nó vẫn đúng khi một chữ cái sai hay kéo theo một chữ sai thứ hai.

Vậy quy tắc là: đổi từng điểm thành xác suất, rồi cộng các xác suất. Viết thành công thức, số chữ cái sai kì vọng trong một đoạn đọc có $L$ chữ cái là $p_1 + p_2 + \dots + p_L$ [@edgar2015].

Vì sao trung bình của các điểm lại hỏng? Điểm là một logarit. Khi cộng các logarit, bạn nhân các xác suất phía sau chúng. Chữ cái kém, chữ mang lại phần lớn số lỗi, khi đó bị các chữ tốt bên cạnh pha loãng.

## Chương trình sai trước

Đây là hàm mà phần lớn mọi người viết. Nó biên dịch được, và nó chạy.

```go file=examples/F6/c09average/main.go region=average
// wrongLetters works with the average score. This is WRONG.
func wrongLetters(scores string) float64 {
    sum := 0.0
    for _, sign := range scores {
        sum += float64(sign) - 33
    }
    average := sum / float64(len(scores))
    return float64(len(scores)) * math.Pow(10, -average/10)
}
```

```text file=examples/F6/c09average/session.txt region=run
$ go run . lambda-reads.fastq
III+       0.0022
read 171   0.1483
all reads  78.3
```

Bạn có thể tính dòng đầu bằng tay. `III+` có các điểm 40, 40, 40 và 10. Các xác suất là 0,0001 ba lần và 0,1 một lần, nên tổng phải là 0,1003. Chương trình nói 0,0022. Con số ấy nhỏ hơn 45 lần, và không có thông báo nào hiện ra.

## Chương trình đúng

Cách sửa là dời một bước vào trong vòng lặp. Mỗi điểm thành một xác suất trước khi cộng bất cứ thứ gì.

```go file=examples/F6/c09sum/main.go region=sum
// wrongLetters adds the chances of a wrong letter, one chance for
// each sign of the score line.
func wrongLetters(scores string) float64 {
    sum := 0.0
    for _, sign := range scores {
        score := float64(sign) - 33
        sum += math.Pow(10, -score/10)
    }
    return sum
}
```

| Vòng | `sign` | `score` | xác suất | `sum` sau vòng này |
| --- | --- | --- | --- | --- |
| 1 | `I` | 40 | 0,0001 | 0,0001 |
| 2 | `I` | 40 | 0,0001 | 0,0002 |
| 3 | `I` | 40 | 0,0001 | 0,0003 |
| 4 | `+` | 10 | 0,1 | 0,1003 |

```text file=examples/F6/c09sum/session.txt region=run
$ go run . lambda-reads.fastq
III+       0.1003
read 171   1.7741
all reads  530.8
```

Dòng đầu khớp với tổng tính bằng tay. Giờ hãy nhìn đoạn đọc 171. Điểm trung bình của nó là 30,2, nghe có vẻ ổn, và chương trình sai đã hứa 0,15 chữ cái sai. Chương trình đúng nói 1,77.

Còn trong cả 1 000 đoạn đọc của virus thì sao? Tổng đúng là 530,8 chữ cái sai trong 154 000, còn tổng sai là 78,3. Tổng đúng nghĩa là 3,4 chữ sai trong 1 000. Có thể như vậy không? Những người khác đã đọc DNA biết trước và đếm được 2,4 trong 1 000 ở một nghiên cứu [@pfeiffer2018], và khoảng 6 cùng 11 trong 1 000 cho hai đầu ở một nghiên cứu khác [@schirmer2015]. Độ lớn như vậy là hợp lí.

**Đổi một dòng.** Thay văn bản `"III+"` bằng `"++++"` trong cả hai chương trình. Bây giờ chương trình nào đúng, và vì sao?

::: pitfall pit:f6-09-average-first (Trung bình che mất một chữ cái kém)
Đừng bao giờ lấy trung bình các điểm Phred rồi đổi kết quả thành xác suất. Hãy đổi trước, cộng sau. Điều này cũng đúng với các thang khác được lập bằng logarit, chẳng hạn pH.
:::

::: check chk:f6-09-two-reads
Đoạn đọc C có các điểm 30, 30, 30 và 10. Đoạn đọc D có 25, 25, 25 và 25. Đoạn nào có trung bình cao hơn, và đoạn nào có ít chữ cái sai kì vọng hơn?
:::
