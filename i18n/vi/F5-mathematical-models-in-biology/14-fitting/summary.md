---
title: Tóm tắt
source: content/F5-mathematical-models-in-biology/14-fitting/summary.md
source_hash: "cdc57e50"
translator: agent:f5-ch14
reviewed_by: ""
---

@fig:f5-14-summary gói cả chương trong ba hình.

::: figure fig:f5-14-summary {fig=f5-14-summary width=1 alt="Ba phần. Phần a: các chấm, một đường cong đi qua chúng và những thanh đứng ngắn chỉ phần dư. Phần b: một thung lũng với điểm thấp nhất và một đường đứt nét nằm ngang cắt nó ở hai chỗ, giữa hai chỗ ấy có mũi tên hai đầu. Phần c: một đốm tròn và một dải dài hẹp, nằm cạnh nhau."}
(a) Khớp là làm cho các phần dư nhỏ. (b) Bề rộng của thung lũng cho cái khoảng. (c) Đốm tròn: biết cả hai tham số. Dải dài: chỉ biết một tổ hợp.
:::

Khớp mô hình là tìm những tham số có khoảng cách nhỏ nhất giữa đường cong và dữ liệu. Ở đây khoảng cách là độ lệch, tổng bình phương các phần dư (@def:f5-14-model-fitting, @sec:seven-tubes-of-sugar).

Với bảy ống của năm 1913, độ lệch có điểm thấp nhất ở tốc độ cao nhất 39,1 và điểm nửa 17,9. Một phần dư thường gặp là 0,67 (@sec:the-smallest-misfit).

Một chia cho tốc độ theo một chia cho lượng đường là một đường thẳng, và nó kéo giãn sai số của những ống chậm. Hãy khớp những gì bạn đã đo (@sec:the-old-straight-line-plot).

Độ hợp lí là xác suất của dữ liệu mà bạn đã thấy, xem như một hàm của các tham số. Với số đếm theo quy luật Poisson, trung bình tốt nhất là số trung bình cộng. Với sai số chuẩn lớn như nhau, hợp lí cực đại là bình phương tối thiểu (@def:f5-14-likelihood-function, @sec:the-likelihood-of-what-you-saw).

Hãy giữ mọi giá trị có $\ln L$ thấp hơn đỉnh nhiều nhất 1,92. Khoảng ấy chỉ đúng khi mô hình đúng (@sec:how-sure-of-a-fitted-number).

Ba ống loãng cố định tỉ số của hai tham số và để lại một thung lũng dài. Lần đo tiếp theo, hãy đo ở nơi hai đầu thung lũng bất đồng nhiều nhất (@sec:the-valley-of-fits).

Tổng số đếm cho $b - d$ và không bao giờ cho hai tốc độ. Đó là thiếu tính nhận dạng được. Chim non đếm riêng, hay độ tản mát của nhiều khuẩn lạc, mang tới phương trình thứ hai (@def:f5-14-identifiability, @sec:births-and-deaths-in-one-count).

Điều này cũng đúng với một mức virus và với cây của các loài đang sống (@sec:fitting-across-scales). Và khớp tốt không phải là chứng minh (@sec:wrong-ideas-about-fitting).

## Thuật ngữ mới

| Thuật ngữ | Mục |
| --- | --- |
| khớp mô hình | @sec:seven-tubes-of-sugar |
| hàm hợp lí | @sec:the-likelihood-of-what-you-saw |
| hợp lí cực đại | @sec:the-likelihood-of-what-you-saw |
| tính nhận dạng được | @sec:births-and-deaths-in-one-count |

## Ký hiệu

| Ký hiệu | Nghĩa | Mục |
| --- | --- | --- |
| $v$ | tốc độ của phản ứng enzyme | @sec:seven-tubes-of-sugar |
| $s$ | nồng độ đường | @sec:seven-tubes-of-sugar |
| $V_\mathrm{max}$ | tốc độ cực đại của phản ứng enzyme | @sec:seven-tubes-of-sugar |
| $K_\mathrm{M}$ | hằng số Michaelis | @sec:seven-tubes-of-sugar |
| $M$ | độ lệch, tổng bình phương các phần dư | @sec:seven-tubes-of-sugar |
| $h$ | phần của tốc độ cực đại | @sec:the-smallest-misfit |
| $\sigma$ | độ lệch chuẩn của một tốc độ đo được | @sec:the-smallest-misfit |
| $\mu$ | số tế bào trung bình trong một ô | @sec:the-likelihood-of-what-you-saw |
| $x$ | số tế bào trong một ô | @sec:the-likelihood-of-what-you-saw |
| $L$ | độ hợp lí của các tham số | @sec:the-likelihood-of-what-you-saw |
| $N$ | số cá thể trong một quần thể | @sec:births-and-deaths-in-one-count |
| $b$ | số sinh trên mỗi cá thể trong một đơn vị thời gian | @sec:births-and-deaths-in-one-count |
| $d$ | số tử trên mỗi cá thể trong một đơn vị thời gian | @sec:births-and-deaths-in-one-count |
| $W$ | phương sai của số đếm trên nhiều khuẩn lạc | @sec:births-and-deaths-in-one-count |

## Nhắc lại

Ba câu hỏi cuối quay về các chương trước.

::: check chk:f5-14-recall
1. Một phép khớp cần ba thứ gì?
2. Vì sao ta bình phương các phần dư trước khi cộng?
3. Vì sao đồ thị lật ngược cho kết quả khớp kém hơn đường cong?
4. Trong hàm hợp lí, cái gì được giữ cố định và cái gì chạy?
5. Khi nào bình phương tối thiểu cũng là hợp lí cực đại?
6. Làm sao lấy được khoảng 95 phần trăm từ độ lệch?
7. Thung lũng của những kết quả khớp là gì, và làm sao rút ngắn nó?
8. Một quần thể phải có bao nhiêu cá thể để đứng yên, khi mỗi cá thể sinh với tốc độ $b$ và chết với tốc độ $d$? (Chương 3, Tốc độ thay đổi.)
9. $K$ trong phương trình logistic nghĩa là gì, và khi $N = K$ thì sự tăng trưởng bằng bao nhiêu? (Chương 4, Giới hạn của tăng trưởng.)
10. Trung bình và phương sai của một số đếm đều bằng 4. Điều này gợi ý quy luật nào, và độ lệch chuẩn là bao nhiêu? (Chương 12, Những con số nhỏ.)
:::
