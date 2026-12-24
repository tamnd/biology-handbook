---
title: Tóm tắt
source: content/F1-biology-by-the-numbers/09-the-speed-of-making/summary.md
source_hash: 790ed49f
translator: agent:f1-ch09
reviewed_by: ""
---

- Một tế bào dựng các phân tử lớn của nó trên các dây chuyền lắp ráp. **Tốc độ tổng hợp** là số đơn phân mà một cỗ máy thêm vào một chuỗi đang lớn mỗi giây, và thời gian để dựng một chuỗi $N$ đơn phân là chiều dài chia cho tốc độ, $t = N/k$ (@sec:the-assembly-line, @eq:f1-09-build-time).
- Một ribosome của một *E. coli* sinh trưởng nhanh thêm khoảng 20 amino acid mỗi giây (@ev:f1-09-ribosome-rate). Vậy một protein điển hình 300 amino acid được dựng trong khoảng 15 giây, và ngay cả một protein dài trong một hai phút (@est:f1-09-translate).
- Hai dây chép chạy nhanh hơn. Một RNA polymerase thêm khoảng 40 tới 80 nucleotide mỗi giây, và một DNA polymerase khoảng 500 tới 1000 nucleotide mỗi giây ở chạc trong một vi khuẩn nhanh (@prin:f1-09-rates). Ba cỗ máy trải hơn một hệ số năm mươi.
- Một chạc sao chép sẽ cần khoảng 77 phút để chép vòng *E. coli* gồm 4,6 triệu cặp base, nên tế bào dùng hai chạc từ một điểm khởi đầu và chép nó trong khoảng 40 phút, gần với vòng đo được (@est:f1-09-one-fork, @est:f1-09-two-forks).
- Một vòng chép mất khoảng 40 phút, thế mà một tế bào nhanh phân chia mỗi 20. Tế bào bắt đầu một vòng mới trước khi vòng cuối kết thúc, nên vòng mang các chạc lồng vào nhau từ hơn một vòng cùng lúc (@sec:copying-the-genome). Một tốc độ đặt một sàn dưới một vòng, nhưng sự chồng lên nhau lách qua nó.
- Để gấp đôi tất cả protein của nó trong một lần phân chia, một tế bào nhanh phải chạy khoảng 40,000 ribosome cùng lúc, khớp với số đếm đo được vài chục nghìn (@est:f1-09-ribosomes). Tốc độ của các ribosome đặt một sàn dưới [[doubling-time>]] mà không số ribosome nào vượt qua được (@eq:f1-09-floor).
- Cùng số học ấy vẫn đúng qua các thang bậc (@sec:speed-of-making-across-scales). Để dựng nhanh hơn, một tế bào không làm nhanh các cỗ máy của nó; nó chạy nhiều cỗ máy hơn cùng lúc, từ nhiều ribosome trên một thông điệp tới hàng chục nghìn điểm khởi đầu trên một hệ gene người.

@fig:f1-09-summary đặt chương lên một bức tranh.

::: figure fig:f1-09-summary {fig=f1-09-summary width=0.8 alt="Một chuỗi ba hộp từ trái sang phải, nối bằng các mũi tên, mỗi hộp là một thời gian làm mẫu từ chương. Hộp thứ nhất, một protein, cho thấy một ribosome và ghi 300 amino acid chia cho 20 mỗi giây bằng khoảng 15 giây. Hộp thứ hai, một hệ gene, cho thấy một vòng với hai chạc và ghi 4,6 triệu base chia cho hai chạc ở 1000 mỗi giây bằng khoảng 40 phút. Hộp thứ ba, một tế bào, cho thấy nhiều ribosome và ghi một nghìn triệu amino acid chia cho 40,000 ribosome bằng khoảng 20 phút. Dưới chuỗi một dòng duy nhất ghi thời gian bằng chiều dài trên tốc độ, và một thanh sàn gạch chân hộp cuối để đánh dấu thời gian phân chia ngắn nhất. Bức tranh cho thấy một quy tắc, một chiều dài chia cho một tốc độ, làm ở ba cỡ từ một phân tử tới cả một tế bào."}
Chương trong một bức tranh. Một quy tắc, $t = N/k$, làm ở ba cỡ: một protein, một hệ gene, một tế bào. Hãy che các đáp số và làm từng cái từ chiều dài và tốc độ. Thanh sàn dưới hộp cuối đánh dấu thời gian phân chia ngắn nhất, được định bởi các ribosome dựng bộ ribosome kế tiếp nhanh thế nào.
:::

## Thuật ngữ mới

| Thuật ngữ mới | Mục |
| --- | --- |
| tốc độ tổng hợp | @sec:the-assembly-line |

## Kí hiệu

| Kí hiệu | Ý nghĩa | Đơn vị | Mục |
| --- | --- | --- | --- |
| $k$ | một tốc độ tổng hợp, số đơn phân một cỗ máy thêm mỗi giây | aa/s hay nt/s | @sec:the-assembly-line |
| $N$ | chiều dài của một chuỗi, tính bằng đơn phân | 1 | @sec:the-assembly-line |
| $t$ | thời gian để dựng một chuỗi | s | @sec:the-assembly-line |
| $v$ | tốc độ của một chạc sao chép | nt/s | @sec:copying-the-genome |
| $N_\mathrm{g}$ | chiều dài của hệ gene, dọc một sợi | nt | @sec:copying-the-genome |
| $N_\mathrm{p}$ | số phân tử protein trong một tế bào | 1 | @sec:building-a-cell |
| $N_\mathrm{aa}$ | chiều dài của một protein điển hình, tính bằng amino acid | aa | @sec:building-a-cell |
| $N_\mathrm{r}$ | số ribosome đang làm việc trong một tế bào | 1 | @sec:building-a-cell |

## Nhắc lại

Hãy gấp sách lại và trả lời ra giấy. Hai câu cuối quay về trường phổ thông và tiến tới một chương sau.

::: check chk:f1-09-recall
1. Một tốc độ tổng hợp là gì, và bạn sẽ cho tốc độ của một ribosome và tốc độ của một DNA polymerase bằng đơn vị nào?
2. Một cỗ máy thêm đơn phân ở tốc độ $k$ vào một chuỗi dài $N$. Hãy viết thời gian để dựng chuỗi.
3. Một ribosome của một *E. coli* sinh trưởng nhanh dựng một protein nhanh thế nào, và một protein điển hình 300 amino acid mất bao lâu?
4. Hãy xếp ba cỗ máy chế tạo theo thứ tự tốc độ, chậm nhất trước, kèm tốc độ của mỗi cỗ.
5. Một chạc cần khoảng 77 phút để chép vòng *E. coli*. Hai chạc thì bao lâu, và vì sao chỉ hai từ một điểm?
6. Một vòng chép mất khoảng 40 phút, thế mà tế bào phân chia mỗi 20. Làm sao mỗi tế bào con vẫn nhận một vòng đầy đủ?
7. Một tế bào nhanh phải chạy khoảng bao nhiêu ribosome để gấp đôi protein của nó trong một lần phân chia, và vì sao thật yên tâm khi điều này khớp với số đếm đo được?
8. Để dựng bất kỳ phân tử nào nhanh hơn, một tế bào không thể làm nhanh một cỗ máy. Thay vào đó nó làm gì, và cho một ví dụ từ chương.
9. Một chuỗi dài 900 đơn phân và cỗ máy thêm 30 mỗi giây. Chuỗi mất bao lâu để dựng? (Phổ thông.)
10. Vì sao tốc độ của các ribosome đặt một sàn dưới mức một tế bào có thể phân chia nhanh thế nào? (Chương này, và [[doubling-time>]] của một chương sau.)
:::
